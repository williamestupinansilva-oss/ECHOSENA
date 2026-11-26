import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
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
        user = Usuario(nombre="Usuario", correo="user@test.local", password="unused", rol="Usuario")
        other = Usuario(nombre="Otro", correo="other@test.local", password="unused", rol="Usuario")
        admin = Usuario(nombre="Admin", correo="admin@test.local", password="unused", rol="Administrador")
        db.add_all([user, other, admin])
        db.commit()
        for item in (user, other, admin):
            db.refresh(item)
        yield TestClient(app), db, user, other, admin
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_perfil_propio_se_consulta_y_actualiza_sin_cambiar_rol(api):
    client, db, user, other, admin = api
    user_auth = auth(user)

    response = client.get("/api/usuarios/me", headers=user_auth)
    assert response.status_code == 200
    assert response.json()["id"] == user.id
    assert response.json()["rol"] == "Usuario"
    assert "password" not in response.json()

    updated = client.put(
        "/api/usuarios/me", json={"nombre": "Nombre actualizado"}, headers=user_auth
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["nombre"] == "Nombre actualizado"
    assert updated.json()["rol"] == "Usuario"

    assert client.put(
        "/api/usuarios/me", json={"rol": "Administrador"}, headers=user_auth
    ).status_code == 422
    assert client.put(
        "/api/usuarios/me", json={"nombre": "Nombre ajeno"}, headers=auth(other)
    ).json()["id"] == other.id
    assert db.query(Usuario).filter_by(id=user.id).one().rol == "Usuario"


def test_usuario_crud_restringido_a_administrador(api):
    client, db, user, other, admin = api
    admin_auth = auth(admin)

    assert client.get("/api/usuarios/").status_code == 401
    assert client.get("/api/usuarios/", headers=auth(user)).status_code == 403
    assert client.get(f"/api/usuarios/{other.id}", headers=auth(user)).status_code == 403
    assert client.get("/api/usuarios/999999", headers=admin_auth).status_code == 404

    listed = client.get("/api/usuarios/", headers=admin_auth)
    assert listed.status_code == 200
    assert {item["id"] for item in listed.json()} == {user.id, other.id, admin.id}

    detail = client.get(f"/api/usuarios/{other.id}", headers=admin_auth)
    assert detail.status_code == 200
    assert detail.json()["correo"] == "other@test.local"
    assert "password" not in detail.json()

    updated = client.put(
        f"/api/usuarios/{other.id}",
        json={"nombre": "Usuario revisado", "correo": "reviewed@echosena.co", "rol": "Administrador"},
        headers=admin_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["nombre"] == "Usuario revisado"
    assert updated.json()["correo"] == "reviewed@echosena.co"
    assert updated.json()["rol"] == "Administrador"

    assert client.put(
        "/api/usuarios/999999", json={"nombre": "No existe"}, headers=admin_auth
    ).status_code == 404
    deleted = client.delete(f"/api/usuarios/{other.id}", headers=admin_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == other.id
    assert client.get(f"/api/usuarios/{other.id}", headers=admin_auth).status_code == 404
    assert client.delete("/api/usuarios/999999", headers=admin_auth).status_code == 404
    assert db.query(Usuario).filter_by(id=other.id).first() is None
