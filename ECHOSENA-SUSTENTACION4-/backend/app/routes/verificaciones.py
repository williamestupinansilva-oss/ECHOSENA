from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import verificacion
from app.schemas.verificacion import VerificacionCreate, VerificacionResponse, VerificacionUpdate
from app.security import require_admin


router = APIRouter(prefix="/api/verificaciones", tags=["Verificaciones"])


@router.get("/", response_model=list[VerificacionResponse])
def listar_verificaciones(db: Session = Depends(get_db), _admin=Depends(require_admin)):
    return verificacion.obtener_verificaciones(db)


@router.get("/{id}", response_model=VerificacionResponse)
def consultar_verificacion(id: int, db: Session = Depends(get_db), _admin=Depends(require_admin)):
    resultado = verificacion.obtener_verificacion(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Verificación no encontrada")
    return resultado


@router.post("/", response_model=VerificacionResponse, status_code=status.HTTP_201_CREATED)
def crear_verificacion(
    datos: VerificacionCreate,
    db: Session = Depends(get_db),
    actual=Depends(require_admin),
):
    return verificacion.crear_verificacion(db, datos, actual.id)


@router.put("/{id}", response_model=VerificacionResponse)
def actualizar_verificacion(
    id: int,
    datos: VerificacionUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = verificacion.actualizar_verificacion(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Verificación no encontrada")
    return resultado


@router.delete("/{id}", response_model=VerificacionResponse)
def eliminar_verificacion(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = verificacion.eliminar_verificacion(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Verificación no encontrada")
    return resultado
