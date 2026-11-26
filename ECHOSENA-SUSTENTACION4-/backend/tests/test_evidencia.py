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
from app.models.evidencia import Evidencia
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
        verification = Verificacion(
            noticia_id=news.id,
            usuario_id=admin.id,
            estado="PENDIENTE",
            observaciones="Fixture de prueba",
        )
        db.add(verification)
        db.commit()
        db.refresh(verification)
        yield TestClient(app), db, user, admin, news, verification
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def auth(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def test_evidencia_crud_y_permisos_administrativos(api):
    client, db, user, admin, news, verification = api
    user_auth = auth(user)
    admin_auth = auth(admin)

    assert client.get("/api/evidencias/").status_code == 401
    assert client.get("/api/evidencias/", headers=user_auth).status_code == 403
    assert client.get("/api/evidencias/999999", headers=admin_auth).status_code == 404

    created = client.post(
        "/api/evidencias/",
        json={
            "verificacion_id": verification.id,
            "nombre": "Documento de referencia",
            "descripcion": "Fuente ficticia para la prueba.",
            "url": "https://example.test/referencia",
        },
        headers=admin_auth,
    )
    assert created.status_code == 201, created.text
    evidence = created.json()
    evidence_id = evidence["id"]
    assert evidence["verificacion_id"] == verification.id
    assert evidence["nombre"] == "Documento de referencia"
    assert evidence["url"] == "https://example.test/referencia"

    assert client.get(f"/api/evidencias/{evidence_id}", headers=admin_auth).json()["id"] == evidence_id
    assert [item["id"] for item in client.get("/api/evidencias/", headers=admin_auth).json()] == [evidence_id]

    updated = client.put(
        f"/api/evidencias/{evidence_id}",
        json={"nombre": "Documento actualizado", "descripcion": "Descripción editada."},
        headers=admin_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["nombre"] == "Documento actualizado"
    assert updated.json()["descripcion"] == "Descripción editada."
    assert client.put(
        f"/api/evidencias/{evidence_id}", json={"nombre": "   "}, headers=admin_auth
    ).status_code == 422
    assert client.put(
        "/api/evidencias/999999", json={"nombre": "No existe"}, headers=admin_auth
    ).status_code == 404

    deleted = client.delete(f"/api/evidencias/{evidence_id}", headers=admin_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == evidence_id
    assert client.get(f"/api/evidencias/{evidence_id}", headers=admin_auth).status_code == 404
    assert client.delete("/api/evidencias/999999", headers=admin_auth).status_code == 404
    assert db.query(Evidencia).filter_by(id=evidence_id).first() is None


def test_evidencia_requiere_verificacion_existente(api):
    client, db, user, admin, news, verification = api
    response = client.post(
        "/api/evidencias/",
        json={"verificacion_id": 999999, "nombre": "Referencia sintética"},
        headers=auth(admin),
    )
    assert response.status_code == 404
