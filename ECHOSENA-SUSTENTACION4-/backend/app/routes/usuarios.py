from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import usuario
from app.schemas.usuario import (
    UsuarioCreate,
    UsuarioProfileUpdate,
    UsuarioResponse,
    UsuarioUpdate,
)
from app.security import get_current_user, require_admin


router = APIRouter(prefix="/api/usuarios", tags=["Usuarios"])


@router.post("/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(datos: UsuarioCreate, db: Session = Depends(get_db)):
    # El alta pública siempre asigna Usuario; `rol` no forma parte del schema.
    return usuario.crear_usuario(db, datos)


@router.get("/me", response_model=UsuarioResponse)
def consultar_perfil(actual=Depends(get_current_user)):
    return actual


@router.put("/me", response_model=UsuarioResponse)
def actualizar_perfil(
    datos: UsuarioProfileUpdate,
    db: Session = Depends(get_db),
    actual=Depends(get_current_user),
):
    actualizado = usuario.actualizar_usuario(db, actual.id, UsuarioUpdate(**datos.model_dump(exclude_unset=True)))
    if actualizado is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return actualizado


@router.get("/", response_model=list[UsuarioResponse])
def listar_usuarios(
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    return usuario.obtener_usuarios(db)


@router.get("/{id}", response_model=UsuarioResponse)
def consultar_usuario(
    id: int,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = usuario.obtener_usuario(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return resultado


@router.put("/{id}", response_model=UsuarioResponse)
def actualizar_usuario(
    id: int,
    datos: UsuarioUpdate,
    db: Session = Depends(get_db),
    _admin=Depends(require_admin),
):
    resultado = usuario.actualizar_usuario(db, id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return resultado


@router.delete("/{id}", response_model=UsuarioResponse)
def eliminar_usuario(
    id: int,
    db: Session = Depends(get_db),
    actual=Depends(require_admin),
):
    if id == actual.id:
        raise HTTPException(status_code=400, detail="No puedes eliminar la cuenta administrativa activa.")
    resultado = usuario.eliminar_usuario(db, id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return resultado
