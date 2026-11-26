from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import comentario, noticia
from app.schemas.comentario import ComentarioCreate, ComentarioResponse, ComentarioUpdate
from app.security import get_current_user, get_optional_user


router = APIRouter(prefix="/api/comentarios", tags=["Comentarios"])


def exigir_noticia_publicada(db: Session, noticia_id: int, usuario_actual):
    registro = noticia.obtener_noticia(db, noticia_id, usuario_actual)
    if registro is None or (registro.estado != "PUBLICADO" and usuario_actual.rol != "Administrador"):
        raise HTTPException(status_code=404, detail="Noticia no encontrada")
    return registro


def exigir_noticia_publica(db: Session, noticia_id: int):
    registro = noticia.obtener_noticia(db, noticia_id)
    if registro is None or registro.estado != "PUBLICADO":
        raise HTTPException(status_code=404, detail="Noticia no encontrada")


@router.get("/noticia/{noticia_id}", response_model=list[ComentarioResponse])
def listar_comentarios_por_noticia(
    noticia_id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    if actual is None:
        exigir_noticia_publica(db, noticia_id)
    else:
        exigir_noticia_publicada(db, noticia_id, actual)
    return comentario.obtener_comentarios_por_noticia(db, noticia_id)


@router.get("/{id}", response_model=ComentarioResponse)
def consultar_comentario(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_optional_user),
):
    resultado = comentario.obtener_comentario(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    if actual is None:
        exigir_noticia_publica(db, resultado.noticia_id)
    else:
        exigir_noticia_publicada(db, resultado.noticia_id, actual)
    return resultado


@router.post("/", response_model=ComentarioResponse, status_code=status.HTTP_201_CREATED)
def crear_comentario(
    datos: ComentarioCreate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    registro = noticia.obtener_noticia(db, datos.noticia_id, actual)
    if registro is None or registro.estado != "PUBLICADO":
        raise HTTPException(status_code=404, detail="Noticia publicada no encontrada")
    return comentario.crear_comentario(db, datos, actual.id)


@router.put("/{id}", response_model=ComentarioResponse)
def actualizar_comentario(
    id: int,
    datos: ComentarioUpdate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    existente = comentario.obtener_comentario(db, id)
    if existente is None:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    if actual.rol != "Administrador" and existente.usuario_id != actual.id:
        raise HTTPException(status_code=403, detail="Solo puedes editar tus propios comentarios.")
    exigir_noticia_publica(db, existente.noticia_id)
    return comentario.actualizar_comentario(db, id, datos)


@router.delete("/{id}", response_model=ComentarioResponse)
def eliminar_comentario(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    existente = comentario.obtener_comentario(db, id)
    if existente is None:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    if actual.rol != "Administrador" and existente.usuario_id != actual.id:
        raise HTTPException(status_code=403, detail="Solo puedes eliminar tus propios comentarios.")
    exigir_noticia_publica(db, existente.noticia_id)
    respuesta = ComentarioResponse.model_validate(existente)
    comentario.eliminar_comentario(db, id)
    return respuesta
