from pydantic import BaseModel, ConfigDict, EmailStr, SecretStr, field_validator

from app.schemas.usuario import UsuarioResponse


class LoginRequest(BaseModel):
    correo: EmailStr
    password: SecretStr

    model_config = ConfigDict(extra="forbid")

    @field_validator("password")
    @classmethod
    def validar_longitud_bcrypt(cls, value: SecretStr) -> SecretStr:
        if len(value.get_secret_value().encode("utf-8")) > 72:
            raise ValueError("La contraseña supera el máximo admitido (72 bytes).")
        return value


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    usuario: UsuarioResponse
