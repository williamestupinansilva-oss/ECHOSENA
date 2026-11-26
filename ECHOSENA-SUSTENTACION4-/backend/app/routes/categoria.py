from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import categoria
from app.schemas.categoria import CategoriaCreate, CategoriaResponse, CategoriaUpdate
from app.security import require_admin


router = APIRouter(prefix="/api/categorias", tags=["Categorías"])


@router.get("/", response_model=list[CategoriaResponse])
def listar_categorias(db: Session = Depends(get_db)):
    return categoria.obtener_categorias(db)


@router.get("/{id}", response_model=CategoriaResponse)
def consultar_categoria(id: int, db: Session = Depends(get_db)):
    resultado = categoria.obtener_categoria(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return resultado


@router.post("/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED)
def crear_categoria(
    datos: CategoriaCreate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    return categoria.crear_categoria(db, datos)


@router.put("/{id}", response_model=CategoriaResponse)
def actualizar_categoria(
    id: int,
    datos: CategoriaUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = categoria.actualizar_categoria(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return resultado


@router.delete("/{id}", response_model=CategoriaResponse)
def eliminar_categoria(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = categoria.eliminar_categoria(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return resultado
