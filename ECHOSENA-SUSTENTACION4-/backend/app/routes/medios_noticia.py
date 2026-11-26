import os
import re
import stat
import uuid
from pathlib import Path
from typing import BinaryIO

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.config.settings import settings
from app.models.medios_noticia import MedioNoticia
from app.models.noticia import Noticia
from app.schemas.medios_noticia import MedioNoticiaResponse
from app.security import get_current_user, get_optional_user


router = APIRouter(prefix="/api/medios-noticia", tags=["Medios de Noticias"])
CHUNK_SIZE = 64 * 1024
IMAGE_MAX_BYTES = 5 * 1024 * 1024
VIDEO_MAX_BYTES = 50 * 1024 * 1024
MAX_IMAGES_PER_NEWS = 5
MAX_VIDEOS_PER_NEWS = 1

# Formato: tipo, MIME canónico, extensiones válidas y prefijo binario esperado.
FILE_TYPES = {
    ".jpg": ("imagen", "image/jpeg", {"image/jpeg", "image/jpg"}),
    ".jpeg": ("imagen", "image/jpeg", {"image/jpeg", "image/jpg"}),
    ".png": ("imagen", "image/png", {"image/png"}),
    ".webp": ("imagen", "image/webp", {"image/webp"}),
    ".mp4": ("video", "video/mp4", {"video/mp4"}),
    ".webm": ("video", "video/webm", {"video/webm"}),
}
STORAGE_NAME_RE = re.compile(r"^[0-9a-f]{32}\.(?:jpg|png|webp|mp4|webm)$")


def _media_root() -> Path:
    configured = os.environ.get("ECHOSENA_MEDIA_DIR") or settings.ECHOSENA_MEDIA_DIR
    if configured:
        root = Path(configured).expanduser()
    else:
        backend_dir = Path(__file__).resolve().parents[2]
        root = backend_dir / "media" / "noticias"
    root.mkdir(parents=True, exist_ok=True, mode=0o750)
    resolved = root.resolve(strict=True)
    if not resolved.is_dir():
        raise HTTPException(status_code=500, detail="El almacenamiento de medios no está disponible.")
    return resolved


def _get_viewable_news(db: Session, noticia_id: int, actual) -> Noticia:
    news = db.query(Noticia).filter(Noticia.id == noticia_id).first()
    if news is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    if news.estado == "PUBLICADO":
        return news
    if actual is not None and actual.rol == "Administrador":
        return news
    if actual is not None and actual.rol == "Usuario" and news.usuario_id == actual.id:
        return news
    raise HTTPException(status_code=404, detail="Noticia no encontrada")


def _get_editable_news(db: Session, noticia_id: int, actual, lock: bool = False) -> Noticia:
    query = db.query(Noticia).filter(Noticia.id == noticia_id)
    if lock:
        query = query.with_for_update()
    news = query.first()
    if news is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    if actual.rol == "Administrador":
        return news
    if actual.rol == "Usuario" and news.estado == "PENDIENTE" and news.usuario_id == actual.id:
        return news
    raise HTTPException(status_code=404, detail="Noticia no encontrada")


def _safe_original_name(filename: str | None) -> str:
    if not filename:
        raise HTTPException(status_code=400, detail="El archivo debe tener nombre y extensión válidos.")
    basename = filename.replace("\\", "/").split("/")[-1]
    basename = "".join(char for char in basename if char.isprintable() and ord(char) >= 32)
    if not basename or len(basename) > 255:
        basename = basename[:255]
    if not basename or "." not in basename:
        raise HTTPException(status_code=400, detail="Extensión de archivo no admitida.")
    return basename


def _expected_type(filename: str, presented_mime: str | None):
    extension = Path(filename).suffix.lower()
    declared = (presented_mime or "").split(";", 1)[0].strip().lower()
    info = FILE_TYPES.get(extension)
    if info is None or declared not in info[2]:
        raise HTTPException(status_code=400, detail="La extensión y el tipo MIME del archivo no son válidos.")
    return extension, info


def _magic_matches(kind: str, extension: str, prefix: bytes) -> bool:
    if extension in {".jpg", ".jpeg"}:
        return prefix.startswith(b"\xff\xd8\xff")
    if extension == ".png":
        return prefix.startswith(b"\x89PNG\r\n\x1a\n")
    if extension == ".webp":
        return len(prefix) >= 12 and prefix[:4] == b"RIFF" and prefix[8:12] == b"WEBP"
    if extension == ".mp4":
        return len(prefix) >= 8 and prefix[4:8] == b"ftyp"
    if extension == ".webm":
        return prefix.startswith(b"\x1a\x45\xdf\xa3")
    return False


def _write_upload(upload: BinaryIO, target: Path, max_bytes: int) -> tuple[int, bytes]:
    total = 0
    prefix = bytearray()
    try:
        with target.open("xb") as destination:
            while True:
                chunk = upload.read(CHUNK_SIZE)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    raise HTTPException(status_code=413, detail="El archivo supera el límite de tamaño permitido.")
                if len(prefix) < 16:
                    prefix.extend(chunk[: 16 - len(prefix)])
                destination.write(chunk)
            destination.flush()
            os.fsync(destination.fileno())
    except Exception:
        target.unlink(missing_ok=True)
        raise
    return total, bytes(prefix)


def _safe_stored_path(medio: MedioNoticia) -> tuple[Path, Path]:
    root = _media_root()
    stored_name = medio.archivo_guardado
    if not STORAGE_NAME_RE.fullmatch(stored_name or ""):
        raise HTTPException(status_code=404, detail="Archivo no encontrado")
    path = root / stored_name
    try:
        metadata = path.lstat()
        resolved = path.resolve(strict=True)
    except (FileNotFoundError, OSError):
        raise HTTPException(status_code=404, detail="Archivo no encontrado") from None
    if stat.S_ISLNK(metadata.st_mode) or resolved.parent != root or not stat.S_ISREG(metadata.st_mode):
        raise HTTPException(status_code=404, detail="Archivo no encontrado")
    return root, path


def _metadata(medio: MedioNoticia) -> dict:
    return {
        "id": medio.id,
        "noticia_id": medio.noticia_id,
        "tipo": medio.tipo,
        "es_portada": medio.es_portada,
        "nombre_archivo": medio.nombre_archivo,
        "tipo_mime": medio.tipo_mime,
        "tamano": medio.tamano,
        "fecha_subida": medio.fecha_subida,
        "url": f"/api/medios-noticia/{medio.id}/archivo",
    }


@router.post("", response_model=MedioNoticiaResponse, status_code=status.HTTP_201_CREATED)
def subir_medio(
    noticia_id: int = Form(...),
    archivo: UploadFile = File(...),
    es_portada: bool = Form(False),
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    _get_editable_news(db, noticia_id, actual)
    original_name = _safe_original_name(archivo.filename)
    extension, (kind, mime, _accepted_mimes) = _expected_type(original_name, archivo.content_type)
    if es_portada and kind != "imagen":
        raise HTTPException(status_code=400, detail="Solo una imagen puede ser portada.")

    max_bytes = IMAGE_MAX_BYTES if kind == "imagen" else VIDEO_MAX_BYTES
    root = _media_root()
    file_id = uuid.uuid4().hex
    staging = root / f"{file_id}.part"
    stored_name = f"{file_id}{'.jpg' if extension == '.jpeg' else extension}"
    final_path = root / stored_name
    moved_to_final = False
    committed = False
    try:
        size, prefix = _write_upload(archivo.file, staging, max_bytes)
        if size == 0 or not _magic_matches(kind, extension, prefix):
            raise HTTPException(status_code=400, detail="El contenido binario no coincide con el tipo declarado.")

        # Bloquea la noticia durante la comprobación de cupos y el cambio de portada.
        news = _get_editable_news(db, noticia_id, actual, lock=True)
        current_count = db.query(MedioNoticia).filter(
            MedioNoticia.noticia_id == noticia_id,
            MedioNoticia.tipo == kind,
        ).count()
        limit = MAX_IMAGES_PER_NEWS if kind == "imagen" else MAX_VIDEOS_PER_NEWS
        if current_count >= limit:
            raise HTTPException(status_code=409, detail="La noticia alcanzó el máximo de archivos de este tipo.")

        existing_cover = db.query(MedioNoticia.id).filter(
            MedioNoticia.noticia_id == noticia_id,
            MedioNoticia.es_portada.is_(True),
        ).first()
        set_as_cover = kind == "imagen" and (es_portada or existing_cover is None)
        if set_as_cover:
            db.query(MedioNoticia).filter(
                MedioNoticia.noticia_id == noticia_id,
                MedioNoticia.es_portada.is_(True),
            ).update({MedioNoticia.es_portada: False}, synchronize_session=False)

        os.replace(staging, final_path)
        moved_to_final = True
        medio = MedioNoticia(
            noticia_id=news.id,
            tipo=kind,
            es_portada=set_as_cover,
            nombre_archivo=original_name,
            archivo_guardado=stored_name,
            tipo_mime=mime,
            tamano=size,
        )
        db.add(medio)
        try:
            db.commit()
        except Exception:
            db.rollback()
            raise
        committed = True
        db.refresh(medio)
        return _metadata(medio)
    except Exception:
        staging.unlink(missing_ok=True)
        if moved_to_final and not committed:
            final_path.unlink(missing_ok=True)
        raise


@router.get("/noticia/{noticia_id}", response_model=list[MedioNoticiaResponse])
def listar_medios(
    noticia_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    _get_viewable_news(db, noticia_id, actual)
    medios = db.query(MedioNoticia).filter(
        MedioNoticia.noticia_id == noticia_id,
    ).order_by(MedioNoticia.id.asc()).all()
    return [_metadata(medio) for medio in medios]


@router.get("/{medio_id}/archivo")
def leer_archivo(
    medio_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    medio = db.query(MedioNoticia).filter(MedioNoticia.id == medio_id).first()
    if medio is None:
        raise HTTPException(status_code=404, detail="Medio no encontrado")
    _get_viewable_news(db, medio.noticia_id, actual)
    _root, path = _safe_stored_path(medio)
    return FileResponse(
        path,
        media_type=medio.tipo_mime,
        filename=medio.nombre_archivo,
        content_disposition_type="inline",
        headers={"X-Content-Type-Options": "nosniff"},
    )


@router.patch("/{medio_id}/portada", response_model=MedioNoticiaResponse)
def seleccionar_portada(
    medio_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    medio = db.query(MedioNoticia).filter(MedioNoticia.id == medio_id).first()
    if medio is None:
        raise HTTPException(status_code=404, detail="Medio no encontrado")
    news = _get_editable_news(db, medio.noticia_id, actual, lock=True)
    if medio.tipo != "imagen":
        raise HTTPException(status_code=400, detail="Solo una imagen puede ser portada.")
    db.query(MedioNoticia).filter(
        MedioNoticia.noticia_id == news.id,
        MedioNoticia.es_portada.is_(True),
    ).update({MedioNoticia.es_portada: False}, synchronize_session=False)
    medio.es_portada = True
    db.commit()
    db.refresh(medio)
    return _metadata(medio)


@router.delete("/{medio_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_medio(
    medio_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    medio = db.query(MedioNoticia).filter(MedioNoticia.id == medio_id).first()
    if medio is None:
        raise HTTPException(status_code=404, detail="Medio no encontrado")
    _get_editable_news(db, medio.noticia_id, actual)
    root, path = _safe_stored_path(medio)
    quarantine = root / f"{uuid.uuid4().hex}.deleting"
    os.replace(path, quarantine)
    try:
        if medio.tipo == "imagen" and medio.es_portada:
            siguiente_portada = (
                db.query(MedioNoticia)
                .filter(
                    MedioNoticia.noticia_id == medio.noticia_id,
                    MedioNoticia.tipo == "imagen",
                    MedioNoticia.id != medio.id,
                )
                .order_by(MedioNoticia.id.asc())
                .first()
            )
            if siguiente_portada is not None:
                siguiente_portada.es_portada = True
        db.delete(medio)
        db.commit()
    except Exception:
        db.rollback()
        os.replace(quarantine, path)
        raise
    quarantine.unlink(missing_ok=True)
    return None
