from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate
from app.security import hash_password


def obtener_usuarios(db: Session):
    return db.query(Usuario).order_by(Usuario.id).all()


def obtener_usuario(db: Session, usuario_id: int):
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def obtener_usuario_por_correo(db: Session, correo: str):
    return db.query(Usuario).filter(Usuario.correo == correo).first()


def crear_usuario(db: Session, datos: UsuarioCreate):
    if obtener_usuario_por_correo(db, str(datos.correo)) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe una cuenta con ese correo.",
        )

    usuario = Usuario(
        nombre=datos.nombre,
        correo=str(datos.correo),
        password=hash_password(datos.password.get_secret_value()),
        rol="Usuario",
    )
    db.add(usuario)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se pudo crear la cuenta; revise el correo.",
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
        existente = obtener_usuario_por_correo(db, str(correo))
        if existente is not None and existente.id != usuario_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe una cuenta con ese correo.",
            )
        valores["correo"] = str(correo)

    for campo, valor in valores.items():
        setattr(usuario, campo, valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se pudo actualizar la cuenta; revise sus datos.",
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
