import bcrypt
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
from app.security import create_access_token, hash_password


@pytest.fixture
def client_and_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)
    db = TestingSession()
    try:
        yield client, db
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def create_user(db, name, email, role="Usuario", password="Password#2026"):
    user = Usuario(
        nombre=name,
        correo=email,
        password=hash_password(password),
        rol=role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def auth_header(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def create_news(db, owner_id, category_id, title, state):
    news = Noticia(
        usuario_id=owner_id,
        categoria_id=category_id,
        titulo=title,
        contenido="Contenido de prueba",
        estado=state,
    )
    db.add(news)
    db.commit()
    db.refresh(news)
    return news


def test_registro_hash_login_y_rechazo_de_rol_cliente(client_and_session):
    client, db = client_and_session
    response = client.post(
        "/api/usuarios/",
        json={"nombre": "Ana", "correo": "ana@example.com", "password": "Password#2026"},
    )
    assert response.status_code == 201
    assert response.json()["rol"] == "Usuario"
    assert "password" not in response.json()

    saved = db.query(Usuario).filter_by(correo="ana@example.com").one()
    assert saved.password != "Password#2026"
    assert bcrypt.checkpw(b"Password#2026", saved.password.encode("utf-8"))

    injected_role = client.post(
        "/api/usuarios/",
        json={
            "nombre": "Intruso",
            "correo": "intruso@example.com",
            "password": "Password#2026",
            "rol": "Administrador",
        },
    )
    assert injected_role.status_code == 422

    login = client.post(
        "/api/auth/login",
        json={"correo": "ana@example.com", "password": "Password#2026"},
    )
    assert login.status_code == 200
    assert login.json()["token_type"] == "bearer"
    assert client.get(
        "/api/usuarios/me",
        headers={"Authorization": f"Bearer {login.json()['access_token']}"},
    ).status_code == 200


def test_autorizacion_de_usuarios_y_recursos_administrativos(client_and_session):
    client, db = client_and_session
    user = create_user(db, "User", "user@example.com")
    user_headers = auth_header(user)

    assert client.get("/api/usuarios/").status_code == 401
    assert client.get("/api/usuarios/", headers=user_headers).status_code == 403
    assert client.get("/api/reportes/", headers=user_headers).status_code == 403
    assert client.get("/api/verificaciones/", headers=user_headers).status_code == 403
    assert client.get("/api/evidencias/", headers=user_headers).status_code == 403

    admin = create_user(db, "Admin", "admin@example.com", "Administrador")
    assert client.get("/api/usuarios/", headers=auth_header(admin)).status_code == 200


def test_noticias_publicas_filtran_estado_y_propiedad(client_and_session):
    client, db = client_and_session
    owner = create_user(db, "Owner", "owner@example.com")
    other = create_user(db, "Other", "other@example.com")
    admin = create_user(db, "Admin", "admin@example.com", "Administrador")
    category = Categoria(nombre="General", descripcion="Prueba")
    db.add(category)
    db.commit()
    db.refresh(category)

    published = create_news(db, owner.id, category.id, "Publicado", "PUBLICADO")
    own_pending = create_news(db, owner.id, category.id, "Pendiente propio", "PENDIENTE")
    other_pending = create_news(db, other.id, category.id, "Pendiente ajeno", "PENDIENTE")

    public_ids = {item["id"] for item in client.get("/api/noticias/").json()}
    assert public_ids == {published.id}

    owner_ids = {
        item["id"]
        for item in client.get("/api/noticias/", headers=auth_header(owner)).json()
    }
    assert owner_ids == {published.id, own_pending.id}
    assert other_pending.id not in owner_ids

    admin_ids = {
        item["id"]
        for item in client.get("/api/noticias/", headers=auth_header(admin)).json()
    }
    assert admin_ids == {published.id, own_pending.id, other_pending.id}


def test_comentarios_derivan_usuario_y_solo_propietario_edita(client_and_session):
    client, db = client_and_session
    owner = create_user(db, "Owner", "owner@example.com")
    other = create_user(db, "Other", "other@example.com")
    category = Categoria(nombre="General", descripcion="Prueba")
    db.add(category)
    db.commit()
    db.refresh(category)
    news = create_news(db, owner.id, category.id, "Publicada", "PUBLICADO")

    payload = {"noticia_id": news.id, "contenido": "Comentario inicial"}
    unauthenticated = client.post("/api/comentarios/", json=payload)
    assert unauthenticated.status_code == 401

    forged = client.post(
        "/api/comentarios/",
        json={**payload, "usuario_id": other.id},
        headers=auth_header(owner),
    )
    assert forged.status_code == 422

    created = client.post("/api/comentarios/", json=payload, headers=auth_header(owner))
    assert created.status_code == 201, created.text
    assert created.json()["usuario_id"] == owner.id
    comment_id = created.json()["id"]

    denied = client.put(
        f"/api/comentarios/{comment_id}",
        json={"contenido": "Modificación no autorizada"},
        headers=auth_header(other),
    )
    assert denied.status_code == 403

    updated = client.put(
        f"/api/comentarios/{comment_id}",
        json={"contenido": "Editado por autor"},
        headers=auth_header(owner),
    )
    assert updated.status_code == 200
    assert updated.json()["contenido"] == "Editado por autor"


def test_imagen_devuelve_url_compatible_y_exige_propietario(client_and_session):
    client, db = client_and_session
    owner = create_user(db, "Owner", "owner@example.com")
    other = create_user(db, "Other", "other@example.com")
    category = Categoria(nombre="General", descripcion="Prueba")
    db.add(category)
    db.commit()
    db.refresh(category)
    news = create_news(db, owner.id, category.id, "Publicada", "PUBLICADO")

    payload = {
        "noticia_id": news.id,
        "nombre_archivo": "foto.png",
        "ruta_archivo": "/media/foto.png",
        "tipo_mime": "image/png",
        "tamano": 128,
    }
    denied = client.post("/api/imagenes-noticia/", json=payload, headers=auth_header(other))
    assert denied.status_code == 403

    created = client.post("/api/imagenes-noticia/", json=payload, headers=auth_header(owner))
    assert created.status_code == 201, created.text
    assert created.json()["ruta_archivo"] == "/media/foto.png"
    assert created.json()["url"] == "/media/foto.png"
