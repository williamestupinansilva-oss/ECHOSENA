from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.noticia import Noticia
from app.models.verificacion import Verificacion
from app.schemas.verificacion import VerificacionCreate, VerificacionUpdate


def obtener_verificaciones(db: Session):
    return db.query(Verificacion).order_by(Verificacion.id.desc()).all()


def obtener_verificacion(db: Session, verificacion_id: int):
    return db.query(Verificacion).filter(Verificacion.id == verificacion_id).first()


def crear_verificacion(db: Session, datos: VerificacionCreate, usuario_id: int):
    if db.query(Noticia.id).filter(Noticia.id == datos.noticia_id).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Noticia no encontrada")
    registro = Verificacion(
        noticia_id=datos.noticia_id,
        usuario_id=usuario_id,
        estado="PENDIENTE",
        observaciones=datos.observaciones,
        fecha_verificacion=datetime.now(timezone.utc).replace(tzinfo=None),
    )
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def actualizar_verificacion(db: Session, verificacion_id: int, datos: VerificacionUpdate):
    registro = obtener_verificacion(db, verificacion_id)
    if registro is None:
        return None
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(registro, campo, valor)
    registro.fecha_verificacion = datetime.now(timezone.utc).replace(tzinfo=None)
    db.commit()
    db.refresh(registro)
    return registro


def eliminar_verificacion(db: Session, verificacion_id: int):
    registro = obtener_verificacion(db, verificacion_id)
    if registro is None:
        return None
    db.delete(registro)
    db.commit()
    return registro
