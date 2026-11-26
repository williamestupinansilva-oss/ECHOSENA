from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr, field_validator


class UsuarioCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=100)
    correo: EmailStr = Field(max_length=150)
    password: SecretStr

    model_config = ConfigDict(extra="forbid")

    @field_validator("nombre")
    @classmethod
    def validar_nombre(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El nombre es obligatorio.")
        return value

    @field_validator("password")
    @classmethod
    def validar_password(cls, value: SecretStr) -> SecretStr:
        password = value.get_secret_value()
        if not password:
            raise ValueError("La contraseña es obligatoria.")
        if len(password.encode("utf-8")) > 72:
            raise ValueError("La contraseña supera el máximo admitido (72 bytes).")
        return value


class UsuarioProfileUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=1, max_length=100)
    correo: EmailStr | None = Field(default=None, max_length=150)

    model_config = ConfigDict(extra="forbid")

    @field_validator("nombre", "correo", mode="before")
    @classmethod
    def rechazar_nulos_explicitos(cls, value):
        if value is None:
            raise ValueError("El campo no puede ser null.")
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValueError("El campo no puede estar vacío.")
        return value


class UsuarioUpdate(UsuarioProfileUpdate):
    rol: Literal["Usuario", "Administrador"] | None = None

    @field_validator("rol", mode="before")
    @classmethod
    def validar_rol(cls, value):
        if value is None:
            raise ValueError("El campo rol no puede ser null.")
        return value


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    correo: str
    rol: str

    model_config = ConfigDict(from_attributes=True)
