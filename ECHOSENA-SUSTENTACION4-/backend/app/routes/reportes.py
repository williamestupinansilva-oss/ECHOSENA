from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import reporte
from app.schemas.reporte import ReporteCreate, ReporteResponse, ReporteUpdate
from app.security import get_current_user, require_admin


router = APIRouter(prefix="/api/reportes", tags=["Reportes"])


@router.get("/", response_model=list[ReporteResponse])
def listar_reportes(db: Session = Depends(get_db), _admin=Depends(require_admin)):
    return reporte.obtener_reportes(db)


@router.get("/{id}", response_model=ReporteResponse)
def consultar_reporte(id: int, db: Session = Depends(get_db), _admin=Depends(require_admin)):
    resultado = reporte.obtener_reporte(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return resultado


@router.post("/", response_model=ReporteResponse, status_code=status.HTTP_201_CREATED)
def crear_reporte(
    datos: ReporteCreate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    return reporte.crear_reporte(db, datos, actual.id)


@router.put("/{id}", response_model=ReporteResponse)
def actualizar_reporte(
    id: int,
    datos: ReporteUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = reporte.actualizar_reporte(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return resultado


@router.delete("/{id}", response_model=ReporteResponse)
def eliminar_reporte(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = reporte.eliminar_reporte(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return resultado
