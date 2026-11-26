from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import noticia
from app.schemas.noticia import (
    NoticiaCreate,
    NoticiaEstadoUpdate,
    NoticiaResponse,
    NoticiaUpdate,
)
from app.security import get_current_user, get_optional_user, require_admin


router = APIRouter(prefix="/api/noticias", tags=["Noticias"])


@router.get("/", response_model=list[NoticiaResponse])
def listar_noticias(
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    return noticia.obtener_noticias(db, actual)


@router.get("/{id}", response_model=NoticiaResponse)
def consultar_noticia(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    resultado = noticia.obtener_noticia(db, id, actual)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    return resultado


@router.post("/", response_model=NoticiaResponse, status_code=status.HTTP_201_CREATED)
def crear_noticia(
    datos: NoticiaCreate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    return noticia.crear_noticia(db, datos, actual.id)


@router.put("/{id}", response_model=NoticiaResponse)
def actualizar_noticia(
    id: int,
    datos: NoticiaUpdate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    existente = noticia.obtener_noticia(db, id, actual)
    if existente is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    if actual.rol != "Administrador" and (
        existente.usuario_id != actual.id or existente.estado != "PENDIENTE"
    ):
        raise HTTPException(status_code=403, detail="Solo puedes editar tus noticias pendientes.")
    return noticia.actualizar_noticia(db, id, datos)


@router.patch("/{id}/estado", response_model=NoticiaResponse)
def cambiar_estado_noticia(
    id: int,
    datos: NoticiaEstadoUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = noticia.actualizar_estado_noticia(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    return resultado


@router.delete("/{id}", response_model=NoticiaResponse)
def eliminar_noticia(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    registro = noticia.obtener_noticia(db, id, _admin)
    if registro is None:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    respuesta = NoticiaResponse.model_validate(registro)
    noticia.eliminar_noticia(db, id)
    return respuesta
