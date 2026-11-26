import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
from app.models.categoria import Categoria
from app.models.comentario import Comentario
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
        db.add_all([owner, other, admin, category])
        db.commit()
        for item in (owner, other, admin, category):
            db.refresh(item)
        news = Noticia(
            usuario_id=owner.id,
            categoria_id=category.id,
            titulo="Noticia pública",
            contenido="Contenido sintético",
            estado="PUBLICADO",
        )
        db.add(news)
        db.commit()
        db.refresh(news)
        yield TestClient(app), db, owner, other, admin, news
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_comentario_crud_y_permisos_de_propiedad(api):
    client, db, owner, other, admin, news = api
    owner_auth = auth(owner)
    other_auth = auth(other)

    assert client.get("/api/comentarios/999999").status_code == 404
    assert client.get(f"/api/comentarios/noticia/{news.id}").status_code == 200

    created = client.post(
        "/api/comentarios/",
        json={"noticia_id": news.id, "contenido": "  Comentario inicial.  "},
        headers=owner_auth,
    )
    assert created.status_code == 201, created.text
    comment = created.json()
    comment_id = comment["id"]
    assert comment["noticia_id"] == news.id
    assert comment["usuario_id"] == owner.id
    assert comment["contenido"] == "Comentario inicial."

    forged_owner = client.post(
        "/api/comentarios/",
        json={"noticia_id": news.id, "contenido": "Autoría falsa", "usuario_id": other.id},
        headers=owner_auth,
    )
    assert forged_owner.status_code == 422

    listing = client.get(f"/api/comentarios/noticia/{news.id}")
    assert listing.status_code == 200
    assert [item["id"] for item in listing.json()] == [comment_id]
    assert client.get(f"/api/comentarios/{comment_id}").status_code == 200

    denied_update = client.put(
        f"/api/comentarios/{comment_id}", json={"contenido": "Ajeno"}, headers=other_auth
    )
    assert denied_update.status_code == 403
    updated = client.put(
        f"/api/comentarios/{comment_id}",
        json={"contenido": "  Comentario editado.  "},
        headers=owner_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["contenido"] == "Comentario editado."

    assert client.delete(f"/api/comentarios/{comment_id}", headers=other_auth).status_code == 403
    deleted = client.delete(f"/api/comentarios/{comment_id}", headers=owner_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == comment_id
    assert client.get(f"/api/comentarios/{comment_id}").status_code == 404
    assert client.delete(f"/api/comentarios/{comment_id}", headers=owner_auth).status_code == 404
    assert db.query(Comentario).filter_by(id=comment_id).first() is None
