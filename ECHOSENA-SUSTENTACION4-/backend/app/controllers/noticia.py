from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.categoria import Categoria
from app.models.noticia import Noticia
from app.schemas.noticia import NoticiaCreate, NoticiaEstadoUpdate, NoticiaUpdate


ESTADOS_PUBLICOS = {"PUBLICADO"}


def obtener_noticias(db: Session, usuario_actual=None):
    consulta = db.query(Noticia)
    if usuario_actual is None:
        consulta = consulta.filter(Noticia.estado == "PUBLICADO")
    elif usuario_actual.rol != "Administrador":
        consulta = consulta.filter(
            or_(Noticia.estado == "PUBLICADO", Noticia.usuario_id == usuario_actual.id)
        )
    return consulta.order_by(
        Noticia.fecha_publicacion.desc(), Noticia.id.desc()
    ).all()


def obtener_noticia(db: Session, noticia_id: int, usuario_actual=None):
    resultado = db.query(Noticia).filter(Noticia.id == noticia_id).first()
    if resultado is None:
        return None
    if resultado.estado in ESTADOS_PUBLICOS:
        return resultado
    if usuario_actual is not None and (
        usuario_actual.rol == "Administrador" or resultado.usuario_id == usuario_actual.id
    ):
        return resultado
    return None


def crear_noticia(db: Session, datos: NoticiaCreate, usuario_id: int):
    if db.query(Categoria.id).filter(Categoria.id == datos.categoria_id).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")

    registro = Noticia(
        usuario_id=usuario_id,
        categoria_id=datos.categoria_id,
        titulo=datos.titulo,
        contenido=datos.contenido,
        estado="PENDIENTE",
    )
    db.add(registro)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No se pudo crear la noticia por conflicto de datos.") from None
    db.refresh(registro)
    return registro


def actualizar_noticia(db: Session, noticia_id: int, datos: NoticiaUpdate):
    registro = db.query(Noticia).filter(Noticia.id == noticia_id).first()
    if registro is None:
        return None

    valores = datos.model_dump(exclude_unset=True)
    if "categoria_id" in valores and db.query(Categoria.id).filter(Categoria.id == valores["categoria_id"]).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    for campo, valor in valores.items():
        setattr(registro, campo, valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No se pudo actualizar la noticia por conflicto de datos.") from None
    db.refresh(registro)
    return registro


def actualizar_estado_noticia(db: Session, noticia_id: int, datos: NoticiaEstadoUpdate):
    registro = db.query(Noticia).filter(Noticia.id == noticia_id).first()
    if registro is None:
        return None

    registro.estado = datos.estado
    if datos.estado == "RECHAZADO":
        registro.motivo_rechazo = datos.motivo_rechazo
        registro.fecha_publicacion = None
    else:
        registro.motivo_rechazo = None
        if registro.fecha_publicacion is None:
            registro.fecha_publicacion = datetime.now(timezone.utc).replace(tzinfo=None)

    db.commit()
    db.refresh(registro)
    return registro


def eliminar_noticia(db: Session, noticia_id: int):
    registro = db.query(Noticia).filter(Noticia.id == noticia_id).first()
    if registro is None:
        return None
    db.delete(registro)
    db.commit()
    return registro
