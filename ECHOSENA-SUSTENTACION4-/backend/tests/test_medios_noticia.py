import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config.database import Base, get_db
from app.main import app
from app.models.categoria import Categoria
from app.models.medios_noticia import MedioNoticia
from app.models.noticia import Noticia
from app.models.usuario import Usuario
from app.security import create_access_token

PNG = b"\x89PNG\r\n\x1a\n" + b"png-data"
JPEG = b"\xff\xd8\xff" + b"jpeg-data"
MP4 = b"\x00\x00\x00\x18ftypisom" + b"video-data"
WEBM = b"\x1a\x45\xdf\xa3" + b"webm-data"


@pytest.fixture
def api(tmp_path, monkeypatch):
    media_dir = tmp_path / "media-root"
    monkeypatch.setenv("ECHOSENA_MEDIA_DIR", str(media_dir))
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
    client = TestClient(app)
    db = testing_session()
    try:
        category = Categoria(nombre="General", descripcion="Prueba")
        owner = Usuario(nombre="Owner", correo="owner@test.local", password="unused", rol="Usuario")
        other = Usuario(nombre="Other", correo="other@test.local", password="unused", rol="Usuario")
        admin = Usuario(nombre="Admin", correo="admin@test.local", password="unused", rol="Administrador")
        db.add_all([category, owner, other, admin])
        db.commit()
        for obj in (category, owner, other, admin):
            db.refresh(obj)
        yield {
            "client": client,
            "db": db,
            "category": category,
            "owner": owner,
            "other": other,
            "admin": admin,
            "media_dir": media_dir,
        }
    finally:
        db.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def news(db, owner_id, category_id, state="PENDIENTE", title="Noticia"):
    item = Noticia(
        usuario_id=owner_id,
        categoria_id=category_id,
        titulo=title,
        contenido="Contenido",
        estado=state,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def headers(user):
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def upload(client, noticia_id, filename, data, mime, auth, *, es_portada=None):
    form = {"noticia_id": str(noticia_id)}
    if es_portada is not None:
        form["es_portada"] = "true" if es_portada else "false"
    return client.post(
        "/api/medios-noticia",
        data=form,
        files={"archivo": (filename, data, mime)},
        headers=auth,
    )


def test_upload_imagen_y_video_validos_y_url_archivo_inline(api):
    client, db = api["client"], api["db"]
    item = news(db, api["owner"].id, api["category"].id)

    image = upload(client, item.id, "foto.PNG", PNG, "image/png", headers(api["owner"]))
    assert image.status_code == 201, image.text
    image_json = image.json()
    assert image_json["tipo"] == "imagen"
    assert image_json["tipo_mime"] == "image/png"
    assert image_json["tamano"] == len(PNG)
    assert image_json["url"] == f"/api/medios-noticia/{image_json['id']}/archivo"
    assert image_json["es_portada"] is True
    assert (api["media_dir"] / db.query(MedioNoticia).filter_by(id=image_json["id"]).one().archivo_guardado).read_bytes() == PNG

    video = upload(client, item.id, "clip.mp4", MP4, "video/mp4", headers(api["owner"]))
    assert video.status_code == 201, video.text
    assert video.json()["tipo"] == "video"
    assert video.json()["es_portada"] is False
    video_file = client.get(video.json()["url"], headers=headers(api["owner"]))
    assert video_file.content == MP4
    assert "inline" in video_file.headers["content-disposition"]

    listed = client.get(
        f"/api/medios-noticia/noticia/{item.id}", headers=headers(api["owner"])
    ).json()
    assert len(listed) == 2
    assert {media["es_portada"] for media in listed} == {True, False}


def test_validacion_de_extension_mime_magic_cupos_y_tamano(api):
    client, db = api["client"], api["db"]
    item = news(db, api["owner"].id, api["category"].id)
    owner_auth = headers(api["owner"])

    assert upload(client, item.id, "photo.png", PNG, "image/jpeg", owner_auth).status_code == 400
    assert upload(client, item.id, "photo.png", b"not-a-png", "image/png", owner_auth).status_code == 400
    assert upload(client, item.id, "photo.exe", PNG, "image/png", owner_auth).status_code == 400
    oversized_image = b"\x89PNG\r\n\x1a\n" + b"x" * (5 * 1024 * 1024)
    assert upload(client, item.id, "large.png", oversized_image, "image/png", owner_auth).status_code == 413

    for index in range(5):
        response = upload(client, item.id, f"{index}.jpg", JPEG, "image/jpeg", owner_auth)
        assert response.status_code == 201, response.text
    sixth = upload(client, item.id, "sixth.jpg", JPEG, "image/jpeg", owner_auth)
    assert sixth.status_code == 409

    assert upload(client, item.id, "first.mp4", MP4, "video/mp4", owner_auth).status_code == 201
    second_video = upload(client, item.id, "second.webm", WEBM, "video/webm", owner_auth)
    assert second_video.status_code == 409

    oversized_video = b"\x00\x00\x00\x18ftyp" + b"v" * (50 * 1024 * 1024)
    fresh_item = news(db, api["owner"].id, api["category"].id, title="Otra noticia")
    assert upload(client, fresh_item.id, "large.mp4", oversized_video, "video/mp4", owner_auth).status_code == 413


def test_permisos_propietario_otro_visitante_y_admin(api):
    client, db = api["client"], api["db"]
    pending = news(db, api["owner"].id, api["category"].id)
    published = news(db, api["owner"].id, api["category"].id, state="PUBLICADO", title="Publicada")
    own_upload = upload(client, pending.id, "propia.png", PNG, "image/png", headers(api["owner"]))
    assert own_upload.status_code == 201

    denied_upload = upload(client, pending.id, "ajena.png", PNG, "image/png", headers(api["other"]))
    assert denied_upload.status_code == 404
    assert client.get(f"/api/medios-noticia/noticia/{pending.id}").status_code == 404
    assert client.get(
        f"/api/medios-noticia/noticia/{pending.id}", headers=headers(api["other"])
    ).status_code == 404

    admin_upload = upload(client, pending.id, "admin.webp", b"RIFF\x00\x00\x00\x00WEBPdata", "image/webp", headers(api["admin"]))
    assert admin_upload.status_code == 201
    assert len(client.get(
        f"/api/medios-noticia/noticia/{pending.id}", headers=headers(api["admin"])
    ).json()) == 2

    public_media = upload(client, published.id, "publica.jpg", JPEG, "image/jpeg", headers(api["admin"]))
    assert public_media.status_code == 201
    assert len(client.get(f"/api/medios-noticia/noticia/{published.id}").json()) == 1
    assert client.get(public_media.json()["url"]).content == JPEG

    rejected = news(db, api["owner"].id, api["category"].id, state="RECHAZADO", title="Rechazada")
    rejected_media = upload(client, rejected.id, "rechazada.png", PNG, "image/png", headers(api["admin"]))
    assert rejected_media.status_code == 201
    owner_view = client.get(f"/api/medios-noticia/noticia/{rejected.id}", headers=headers(api["owner"]))
    assert owner_view.status_code == 200 and len(owner_view.json()) == 1
    assert client.get(f"/api/medios-noticia/noticia/{rejected.id}").status_code == 404


def test_eliminar_y_seguridad_de_path(api, tmp_path):
    client, db = api["client"], api["db"]
    item = news(db, api["owner"].id, api["category"].id)
    created = upload(client, item.id, "borrar.png", PNG, "image/png", headers(api["owner"]))
    second = upload(client, item.id, "conservar.png", PNG, "image/png", headers(api["owner"]))
    medium_id = created.json()["id"]
    second_id = second.json()["id"]
    saved = db.query(MedioNoticia).filter_by(id=medium_id).one()
    stored_file = api["media_dir"] / saved.archivo_guardado
    assert stored_file.exists()

    assert client.delete(f"/api/medios-noticia/{medium_id}", headers=headers(api["other"])).status_code == 404
    assert client.delete(f"/api/medios-noticia/{medium_id}", headers=headers(api["owner"])).status_code == 204
    assert not stored_file.exists()
    assert db.query(MedioNoticia).filter_by(id=medium_id).first() is None
    remaining = db.query(MedioNoticia).filter_by(id=second_id).one()
    assert remaining.es_portada is True

    unsafe = upload(client, item.id, "unsafe.png", PNG, "image/png", headers(api["owner"]))
    unsafe_id = unsafe.json()["id"]
    outside = tmp_path / "outside.txt"
    outside.write_text("no borrar")
    db.query(MedioNoticia).filter_by(id=unsafe_id).one().archivo_guardado = "../outside.txt"
    db.commit()
    assert client.get(f"/api/medios-noticia/{unsafe_id}/archivo", headers=headers(api["owner"])).status_code == 404
    assert client.delete(f"/api/medios-noticia/{unsafe_id}", headers=headers(api["owner"])).status_code == 404
    assert outside.read_text() == "no borrar"
    assert db.query(MedioNoticia).filter_by(id=unsafe_id).first() is not None


def test_portada_unica_patch_solo_imagen_y_autorizacion(api):
    client, db = api["client"], api["db"]
    item = news(db, api["owner"].id, api["category"].id)
    owner_auth = headers(api["owner"])
    first = upload(client, item.id, "first.jpg", JPEG, "image/jpeg", owner_auth)
    second = upload(client, item.id, "second.png", PNG, "image/png", owner_auth, es_portada=True)
    assert first.status_code == second.status_code == 201
    assert first.json()["es_portada"] is True
    assert second.json()["es_portada"] is True
    assert sum(m["es_portada"] for m in client.get(
        f"/api/medios-noticia/noticia/{item.id}", headers=owner_auth
    ).json()) == 1

    video_as_cover = upload(client, item.id, "cover.mp4", MP4, "video/mp4", owner_auth, es_portada=True)
    assert video_as_cover.status_code == 400
    video = upload(client, item.id, "clip.webm", WEBM, "video/webm", owner_auth)
    assert video.status_code == 201
    assert client.patch(video.json()["url"].replace("/archivo", "/portada"), headers=owner_auth).status_code == 400

    denied = client.patch(
        f"/api/medios-noticia/{second.json()['id']}/portada", headers=headers(api["other"])
    )
    assert denied.status_code == 404
    changed = client.patch(f"/api/medios-noticia/{first.json()['id']}/portada", headers=owner_auth)
    assert changed.status_code == 200
    assert changed.json()["es_portada"] is True
    assert sum(m["es_portada"] for m in client.get(
        f"/api/medios-noticia/noticia/{item.id}", headers=owner_auth
    ).json()) == 1


def test_categoria_existente_obligatoria_al_crear_noticia(api):
    client = api["client"]
    auth = headers(api["owner"])
    base_payload = {"titulo": "Noticia clasificada", "contenido": "Contenido de prueba"}

    valid = client.post(
        "/api/noticias/",
        json={**base_payload, "categoria_id": api["category"].id},
        headers=auth,
    )
    assert valid.status_code == 201, valid.text
    assert valid.json()["categoria_id"] == api["category"].id
    assert valid.json()["estado"] == "PENDIENTE"

    invalid = client.post(
        "/api/noticias/",
        json={**base_payload, "categoria_id": 999999},
        headers=auth,
    )
    assert invalid.status_code == 404
    missing = client.post("/api/noticias/", json=base_payload, headers=auth)
    assert missing.status_code == 422
