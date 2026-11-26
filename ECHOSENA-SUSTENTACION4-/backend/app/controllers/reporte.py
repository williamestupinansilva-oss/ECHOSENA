from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.noticia import Noticia
from app.models.reporte import Reporte
from app.schemas.reporte import ReporteCreate, ReporteUpdate


def obtener_reportes(db: Session):
    return db.query(Reporte).order_by(Reporte.id.desc()).all()


def obtener_reporte(db: Session, reporte_id: int):
    return db.query(Reporte).filter(Reporte.id == reporte_id).first()


def crear_reporte(db: Session, datos: ReporteCreate, usuario_id: int):
    noticia = db.query(Noticia).filter(Noticia.id == datos.noticia_id).first()
    if noticia is None or noticia.estado != "PUBLICADO":
        raise HTTPException(status_code=404, detail="Noticia publicada no encontrada")
    registro = Reporte(
        noticia_id=datos.noticia_id,
        usuario_id=usuario_id,
        motivo=datos.motivo,
        estado="Pendiente",
    )
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def actualizar_reporte(db: Session, reporte_id: int, datos: ReporteUpdate):
    registro = obtener_reporte(db, reporte_id)
    if registro is None:
        return None
    registro.estado = datos.estado
    db.commit()
    db.refresh(registro)
    return registro


def eliminar_reporte(db: Session, reporte_id: int):
    registro = obtener_reporte(db, reporte_id)
    if registro is None:
        return None
    db.delete(registro)
    db.commit()
    return registro
