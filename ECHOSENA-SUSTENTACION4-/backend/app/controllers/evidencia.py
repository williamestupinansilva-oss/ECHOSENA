from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.evidencia import Evidencia
from app.models.verificacion import Verificacion
from app.schemas.evidencia import EvidenciaCreate, EvidenciaUpdate


def obtener_evidencias(db: Session):
    return db.query(Evidencia).order_by(Evidencia.id.desc()).all()


def obtener_evidencia(db: Session, evidencia_id: int):
    return db.query(Evidencia).filter(Evidencia.id == evidencia_id).first()


def crear_evidencia(db: Session, datos: EvidenciaCreate):
    if db.query(Verificacion.id).filter(Verificacion.id == datos.verificacion_id).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Verificación no encontrada")
    registro = Evidencia(
        verificacion_id=datos.verificacion_id,
        nombre=datos.nombre,
        descripcion=datos.descripcion,
        url=datos.url,
    )
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def actualizar_evidencia(db: Session, evidencia_id: int, datos: EvidenciaUpdate):
    registro = obtener_evidencia(db, evidencia_id)
    if registro is None:
        return None
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(registro, campo, valor)
    db.commit()
    db.refresh(registro)
    return registro


def eliminar_evidencia(db: Session, evidencia_id: int):
    registro = obtener_evidencia(db, evidencia_id)
    if registro is None:
        return None
    db.delete(registro)
    db.commit()
    return registro
