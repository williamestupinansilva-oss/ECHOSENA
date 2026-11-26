from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import evidencia
from app.schemas.evidencia import EvidenciaCreate, EvidenciaResponse, EvidenciaUpdate
from app.security import require_admin


router = APIRouter(prefix="/api/evidencias", tags=["Evidencias"])


@router.get("/", response_model=list[EvidenciaResponse])
def listar_evidencias(db: Session = Depends(get_db), _admin=Depends(require_admin)):
    return evidencia.obtener_evidencias(db)


@router.get("/{id}", response_model=EvidenciaResponse)
def consultar_evidencia(id: int, db: Session = Depends(get_db), _admin=Depends(require_admin)):
    resultado = evidencia.obtener_evidencia(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Evidencia no encontrada")
    return resultado


@router.post("/", response_model=EvidenciaResponse, status_code=status.HTTP_201_CREATED)
def crear_evidencia(
    datos: EvidenciaCreate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    return evidencia.crear_evidencia(db, datos)


@router.put("/{id}", response_model=EvidenciaResponse)
def actualizar_evidencia(
    id: int,
    datos: EvidenciaUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = evidencia.actualizar_evidencia(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Evidencia no encontrada")
    return resultado


@router.delete("/{id}", response_model=EvidenciaResponse)
def eliminar_evidencia(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = evidencia.eliminar_evidencia(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Evidencia no encontrada")
    return resultado
