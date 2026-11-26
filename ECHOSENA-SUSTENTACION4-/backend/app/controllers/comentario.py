from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.comentario import Comentario
from app.schemas.comentario import ComentarioCreate, ComentarioUpdate


def obtener_comentarios_por_noticia(db: Session, noticia_id: int):
    return (
        db.query(Comentario)
        .filter(Comentario.noticia_id == noticia_id)
        .order_by(Comentario.fecha_creacion.asc(), Comentario.id.asc())
        .all()
    )


def obtener_comentario(db: Session, comentario_id: int):
    return db.query(Comentario).filter(Comentario.id == comentario_id).first()


def crear_comentario(db: Session, datos: ComentarioCreate, usuario_id: int):
    registro = Comentario(
        noticia_id=datos.noticia_id,
        usuario_id=usuario_id,
        contenido=datos.contenido,
    )
    db.add(registro)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(registro)
    return registro


def actualizar_comentario(db: Session, comentario_id: int, datos: ComentarioUpdate):
    registro = obtener_comentario(db, comentario_id)
    if registro is None:
        return None
    registro.contenido = datos.contenido
    db.commit()
    db.refresh(registro)
    return registro


def eliminar_comentario(db: Session, comentario_id: int):
    registro = obtener_comentario(db, comentario_id)
    if registro is None:
        return None
    db.delete(registro)
    db.commit()
    return registro
