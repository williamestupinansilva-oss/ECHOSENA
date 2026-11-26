import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
from app.models.categoria import Categoria
from app.models.noticia import Noticia
from app.models.usuario import Usuario
from app.security import create_access_token


@pytest.fixture
def api():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    testing_session = sessionmaker(bind=engine, autoflush=False, autocommit=False)

    def override_get_db():
        db = testing_session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    db = testing_session()
    try:
        owner = Usuario(nombre="Autor", correo="owner@test.local", password="unused", rol="Usuario")
        other = Usuario(nombre="Otro", correo="other@test.local", password="unused", rol="Usuario")
        admin = Usuario(nombre="Admin", correo="admin@test.local", password="unused", rol="Administrador")
        category = Categoria(nombre="General", descripcion="Prueba")
        other_category = Categoria(nombre="Comunidad", descripcion="Otra categoría")
        db.add_all([owner, other, admin, category, other_category])
        db.commit()
        for item in (owner, other, admin, category, other_category):
            db.refresh(item)
        yield TestClient(app), db, owner, other, admin, category, other_category
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_noticia_crud_propiedad_moderacion_y_eliminacion(api):
    client, db, owner, other, admin, category, other_category = api
    owner_auth = auth(owner)
    other_auth = auth(other)
    admin_auth = auth(admin)

    assert client.get("/api/noticias/999999").status_code == 404
    assert client.post(
        "/api/noticias/",
        json={
            "categoria_id": category.id,
            "titulo": "Sin sesión",
            "contenido": "Cuerpo de prueba",
        },
    ).status_code == 401

    created = client.post(
        "/api/noticias/",
        json={
            "categoria_id": category.id,
            "titulo": "  Primera noticia  ",
            "contenido": "  Texto inicial.  ",
        },
        headers=owner_auth,
    )
    assert created.status_code == 201, created.text
    news = created.json()
    news_id = news["id"]
    assert news["usuario_id"] == owner.id
    assert news["categoria_id"] == category.id
    assert news["titulo"] == "Primera noticia"
    assert news["contenido"] == "Texto inicial."
    assert news["estado"] == "PENDIENTE"

    assert client.get(f"/api/noticias/{news_id}", headers=owner_auth).status_code == 200
    assert client.get(f"/api/noticias/{news_id}").status_code == 404
    assert client.get(f"/api/noticias/{news_id}", headers=other_auth).status_code == 404

    updated = client.put(
        f"/api/noticias/{news_id}",
        json={"titulo": "Título corregido", "categoria_id": other_category.id},
        headers=owner_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["titulo"] == "Título corregido"
    assert updated.json()["categoria_id"] == other_category.id
    assert client.put(
        f"/api/noticias/{news_id}", json={"titulo": "No autorizada"}, headers=other_auth
    ).status_code == 404
    assert client.put(
        f"/api/noticias/{news_id}", json={"categoria_id": 999999}, headers=owner_auth
    ).status_code == 404

    assert client.patch(
        f"/api/noticias/{news_id}/estado", json={"estado": "RECHAZADO"}, headers=admin_auth
    ).status_code == 422
    rejected = client.patch(
        f"/api/noticias/{news_id}/estado",
        json={"estado": "RECHAZADO", "motivo_rechazo": "Falta verificar la fuente."},
        headers=admin_auth,
    )
    assert rejected.status_code == 200, rejected.text
    assert rejected.json()["estado"] == "RECHAZADO"
    assert rejected.json()["motivo_rechazo"] == "Falta verificar la fuente."
    assert client.get(f"/api/noticias/{news_id}").status_code == 404
    assert client.get(f"/api/noticias/{news_id}", headers=owner_auth).status_code == 200

    published = client.patch(
        f"/api/noticias/{news_id}/estado", json={"estado": "PUBLICADO"}, headers=admin_auth
    )
    assert published.status_code == 200, published.text
    assert published.json()["estado"] == "PUBLICADO"
    assert published.json()["motivo_rechazo"] is None
    assert client.get(f"/api/noticias/{news_id}").status_code == 200
    assert client.patch(
        "/api/noticias/999999/estado", json={"estado": "PUBLICADO"}, headers=admin_auth
    ).status_code == 404

    deleted = client.delete(f"/api/noticias/{news_id}", headers=admin_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == news_id
    assert client.get(f"/api/noticias/{news_id}").status_code == 404
    assert client.delete("/api/noticias/999999", headers=admin_auth).status_code == 404
    assert db.query(Noticia).filter_by(id=news_id).first() is None
