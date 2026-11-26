from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.controllers import usuario
from app.schemas.auth import LoginRequest, TokenResponse
from app.security import create_access_token, hash_password, verify_password


router = APIRouter(prefix="/api/auth", tags=["Autenticación"])


@router.post("/login", response_model=TokenResponse)
def iniciar_sesion(datos: LoginRequest, db: Session = Depends(get_db)):
    cuenta = usuario.obtener_usuario_por_correo(db, datos.correo)
    password = datos.password.get_secret_value()

    if cuenta is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña no válidos.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    valido, requiere_rehash = verify_password(password, cuenta.password)
    if not valido:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña no válidos.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if requiere_rehash:
        cuenta.password = hash_password(password)
        db.commit()
        db.refresh(cuenta)

    return TokenResponse(
        access_token=create_access_token(cuenta.id),
        usuario=cuenta,
    )
