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
from app.models.verificacion import Verificacion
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
        user = Usuario(nombre="Usuario", correo="user@test.local", password="unused", rol="Usuario")
        admin = Usuario(nombre="Admin", correo="admin@test.local", password="unused", rol="Administrador")
        category = Categoria(nombre="General", descripcion="Prueba")
        db.add_all([user, admin, category])
        db.commit()
        for item in (user, admin, category):
            db.refresh(item)
        news = Noticia(
            usuario_id=user.id,
            categoria_id=category.id,
            titulo="Noticia a verificar",
            contenido="Contenido sintético",
            estado="PUBLICADO",
        )
        db.add(news)
        db.commit()
        db.refresh(news)
        yield TestClient(app), db, user, admin, news
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_verificacion_crud_y_permisos_administrativos(api):
    client, db, user, admin, news = api
    user_auth = auth(user)
    admin_auth = auth(admin)

    assert client.get("/api/verificaciones/").status_code == 401
    assert client.get("/api/verificaciones/", headers=user_auth).status_code == 403
    assert client.get("/api/verificaciones/999999", headers=admin_auth).status_code == 404

    created = client.post(
        "/api/verificaciones/",
        json={"noticia_id": news.id, "observaciones": "Revisión inicial."},
        headers=admin_auth,
    )
    assert created.status_code == 201, created.text
    verification = created.json()
    verification_id = verification["id"]
    assert verification["noticia_id"] == news.id
    assert verification["usuario_id"] == admin.id
    assert verification["estado"] == "PENDIENTE"
    assert verification["observaciones"] == "Revisión inicial."

    assert client.get(f"/api/verificaciones/{verification_id}", headers=admin_auth).json()["id"] == verification_id
    assert [item["id"] for item in client.get("/api/verificaciones/", headers=admin_auth).json()] == [verification_id]

    updated = client.put(
        f"/api/verificaciones/{verification_id}",
        json={"estado": "VERIFICADA", "observaciones": "Comprobada."},
        headers=admin_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["estado"] == "VERIFICADA"
    assert updated.json()["observaciones"] == "Comprobada."
    assert client.put(
        f"/api/verificaciones/{verification_id}", json={"estado": "DESCONOCIDA"}, headers=admin_auth
    ).status_code == 422
    assert client.put(
        "/api/verificaciones/999999", json={"observaciones": "Nada"}, headers=admin_auth
    ).status_code == 404

    deleted = client.delete(f"/api/verificaciones/{verification_id}", headers=admin_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == verification_id
    assert client.get(f"/api/verificaciones/{verification_id}", headers=admin_auth).status_code == 404
    assert client.delete("/api/verificaciones/999999", headers=admin_auth).status_code == 404
    assert db.query(Verificacion).filter_by(id=verification_id).first() is None


def test_verificacion_requiere_una_noticia_existente(api):
    client, db, user, admin, news = api
    response = client.post(
        "/api/verificaciones/",
        json={"noticia_id": 999999, "observaciones": "Prueba sintética."},
        headers=auth(admin),
    )
    assert response.status_code == 404
