from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import imagen_noticia, noticia
from app.schemas.imagen_noticia import ImagenNoticiaCreate, ImagenNoticiaResponse
from app.security import get_current_user, get_optional_user


router = APIRouter(prefix="/api/imagenes-noticia", tags=["Imágenes de Noticias"])


def _acceso_noticia(db: Session, noticia_id: int, actual):
    registro = noticia.obtener_noticia(db, noticia_id, actual)
    if registro is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    if registro.estado != "PUBLICADO" and (actual is None or actual.rol != "Administrador"):
        if actual is None or actual.id != registro.usuario_id:
            raise HTTPException(status_code=404, detail="Noticia no encontrada")
    return registro


@router.get("/noticia/{noticia_id}", response_model=list[ImagenNoticiaResponse])
def listar_imagenes_por_noticia(
    noticia_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    _acceso_noticia(db, noticia_id, actual)
    return imagen_noticia.obtener_imagenes_por_noticia(db, noticia_id)


@router.get("/{id}", response_model=ImagenNoticiaResponse)
def consultar_imagen(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    resultado = imagen_noticia.obtener_imagen(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Imagen no encontrada")
    _acceso_noticia(db, resultado.noticia_id, actual)
    return resultado


@router.post("/", response_model=ImagenNoticiaResponse, status_code=status.HTTP_201_CREATED)
def crear_imagen(
    datos: ImagenNoticiaCreate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    registro = _acceso_noticia(db, datos.noticia_id, actual)
    if actual.rol != "Administrador" and registro.usuario_id != actual.id:
        raise HTTPException(status_code=403, detail="Solo puedes adjuntar imágenes a tus noticias.")
    return imagen_noticia.crear_imagen(db, datos)


@router.delete("/{id}", response_model=ImagenNoticiaResponse)
def eliminar_imagen(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    existente = imagen_noticia.obtener_imagen(db, id)
    if existente is None:
        raise HTTPException(status_code=404, detail="Imagen no encontrada")
    registro = _acceso_noticia(db, existente.noticia_id, actual)
    if actual.rol != "Administrador" and registro.usuario_id != actual.id:
        raise HTTPException(status_code=403, detail="Solo puedes eliminar imágenes de tus noticias.")
    return imagen_noticia.eliminar_imagen(db, id)
