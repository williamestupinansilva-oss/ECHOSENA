import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
from app.models.categoria import Categoria
from app.models.noticia import Noticia
from app.models.reporte import Reporte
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
        category = Categoria(nombre="General", descripcion="Prueba")
        db.add_all([user, admin, category])
        db.commit()
        for item in (user, admin, category):
            db.refresh(item)
        news = Noticia(
            usuario_id=user.id,
            categoria_id=category.id,
            titulo="Noticia pública",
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


def test_reporte_crud_creacion_autenticada_y_revision_admin(api):
    client, db, user, admin, news = api
    user_auth = auth(user)
    admin_auth = auth(admin)

    assert client.get("/api/reportes/").status_code == 401
    assert client.get("/api/reportes/", headers=user_auth).status_code == 403
    assert client.get("/api/reportes/999999", headers=admin_auth).status_code == 404

    created = client.post(
        "/api/reportes/",
        json={"noticia_id": news.id, "motivo": "La fecha parece incorrecta."},
        headers=user_auth,
    )
    assert created.status_code == 201, created.text
    report = created.json()
    report_id = report["id"]
    assert report["usuario_id"] == user.id
    assert report["noticia_id"] == news.id
    assert report["motivo"] == "La fecha parece incorrecta."
    assert report["estado"] == "Pendiente"

    assert client.get(f"/api/reportes/{report_id}", headers=admin_auth).json()["id"] == report_id
    assert [item["id"] for item in client.get("/api/reportes/", headers=admin_auth).json()] == [report_id]
    assert client.get(f"/api/reportes/{report_id}", headers=user_auth).status_code == 403

    updated = client.put(
        f"/api/reportes/{report_id}",
        json={"estado": "Aceptado"},
        headers=admin_auth,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["estado"] == "Aceptado"
    assert client.put(
        f"/api/reportes/{report_id}", json={"estado": "INVALIDO"}, headers=admin_auth
    ).status_code == 422
    assert client.put(
        "/api/reportes/999999", json={"estado": "Rechazado"}, headers=admin_auth
    ).status_code == 404

    deleted = client.delete(f"/api/reportes/{report_id}", headers=admin_auth)
    assert deleted.status_code == 200, deleted.text
    assert deleted.json()["id"] == report_id
    assert client.get(f"/api/reportes/{report_id}", headers=admin_auth).status_code == 404
    assert client.delete("/api/reportes/999999", headers=admin_auth).status_code == 404
    assert db.query(Reporte).filter_by(id=report_id).first() is None


def test_reporte_solo_se_crea_para_noticia_publicada(api):
    client, db, user, admin, news = api
    pending = Noticia(
        usuario_id=user.id,
        categoria_id=news.categoria_id,
        titulo="Pendiente",
        contenido="Contenido sintético",
        estado="PENDIENTE",
    )
    db.add(pending)
    db.commit()
    db.refresh(pending)

    response = client.post(
        "/api/reportes/",
        json={"noticia_id": pending.id, "motivo": "Revisar."},
        headers=auth(user),
    )
    assert response.status_code == 404
