import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
from app.models.categoria import Categoria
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
        admin = Usuario(nombre="Admin", correo="admin@test.local", password="unused", rol="Administrador")
        db.add_all([user, admin])
        db.commit()
        db.refresh(user)
        db.refresh(admin)
        yield TestClient(app), db, user, admin
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_categoria_crud_publico_y_restriccion_administrativa(api):
    client, db, user, admin = api

    assert client.get("/api/categorias/").status_code == 200
    assert client.get("/api/categorias/999999").status_code == 404
    assert client.post("/api/categorias/", json={"nombre": "Sin permiso"}).status_code == 401
    assert client.post(
        "/api/categorias/", json={"nombre": "Sin permiso"}, headers=auth(user)
    ).status_code == 403

    created = client.post(
        "/api/categorias/",
        json={"nombre": "Actualidad", "descripcion": "Noticias locales"},
        headers=auth(admin),
    )
    assert created.status_code == 201, created.text
    category = created.json()
    category_id = category["id"]
    assert category["nombre"] == "Actualidad"
    assert client.get(f"/api/categorias/{category_id}").json()["descripcion"] == "Noticias locales"
    assert [item["id"] for item in client.get("/api/categorias/").json()] == [category_id]

    updated = client.put(
        f"/api/categorias/{category_id}",
        json={"descripcion": "Información regional"},
        headers=auth(admin),
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["nombre"] == "Actualidad"
    assert updated.json()["descripcion"] == "Información regional"

    assert client.put(
        "/api/categorias/999999", json={"nombre": "Faltante"}, headers=auth(admin)
    ).status_code == 404
    deleted = client.delete(f"/api/categorias/{category_id}", headers=auth(admin))
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == category_id
    assert client.get(f"/api/categorias/{category_id}").status_code == 404
    assert client.delete("/api/categorias/999999", headers=auth(admin)).status_code == 404
    assert db.query(Categoria).filter_by(id=category_id).first() is None
