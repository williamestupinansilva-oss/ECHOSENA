from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate
from app.security import hash_password


def _normalizar_correo(correo: str) -> str:
    return str(correo).strip().lower()


def obtener_usuarios(db: Session):
    return db.query(Usuario).order_by(Usuario.id).all()


def obtener_usuario(db: Session, usuario_id: int):
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def obtener_usuario_por_correo(db: Session, correo: str):
    correo_limpio = _normalizar_correo(correo)
    return (
        db.query(Usuario)
        .filter(func.lower(func.trim(Usuario.correo)) == correo_limpio)
        .first()
    )


def crear_usuario(db: Session, datos: UsuarioCreate):
    correo_limpio = _normalizar_correo(datos.correo)
    if obtener_usuario_por_correo(db, correo_limpio) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe una cuenta con ese correo.",
        )

    usuario = Usuario(
        nombre=datos.nombre.strip(),
        correo=correo_limpio,
        password=hash_password(datos.password.get_secret_value()),
        rol="Usuario",
    )
    db.add(usuario)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        error_detalle = str(getattr(exc, "orig", exc))
        print("ERROR INTEGRITY CREAR USUARIO:", error_detalle)
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"No se pudo crear la cuenta: {error_detalle}",
        ) from None
    db.refresh(usuario)
    return usuario


def actualizar_usuario(db: Session, usuario_id: int, datos: UsuarioUpdate):
    usuario = obtener_usuario(db, usuario_id)
    if usuario is None:
        return None

    valores = datos.model_dump(exclude_unset=True)
    correo = valores.get("correo")
    if correo is not None:
        correo_limpio = _normalizar_correo(correo)
        existente = obtener_usuario_por_correo(db, correo_limpio)
        if existente is not None and existente.id != usuario_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe una cuenta con ese correo.",
            )
        valores["correo"] = correo_limpio

    for campo, valor in valores.items():
        setattr(usuario, campo, valor)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        error_detalle = str(getattr(exc, "orig", exc))
        print("ERROR INTEGRITY ACTUALIZAR USUARIO:", error_detalle)
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"No se pudo actualizar la cuenta: {error_detalle}",
        ) from None
    db.refresh(usuario)
    return usuario


def eliminar_usuario(db: Session, usuario_id: int):
    usuario = obtener_usuario(db, usuario_id)
    if usuario is None:
        return None
    db.delete(usuario)
    db.commit()
    return usuario