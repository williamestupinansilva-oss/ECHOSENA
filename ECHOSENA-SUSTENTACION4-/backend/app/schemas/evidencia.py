from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class EvidenciaCreate(BaseModel):
    verificacion_id: int = Field(gt=0)
    nombre: str = Field(min_length=1, max_length=255)
    descripcion: str | None = None
    url: str | None = Field(default=None, max_length=500)

    model_config = ConfigDict(extra="forbid")

    @field_validator("nombre")
    @classmethod
    def validar_nombre(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El nombre es obligatorio.")
        return value


class EvidenciaUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=1, max_length=255)
    descripcion: str | None = None
    url: str | None = Field(default=None, max_length=500)

    model_config = ConfigDict(extra="forbid")

    @field_validator("nombre", mode="before")
    @classmethod
    def validar_nombre(cls, value):
        if value is None:
            raise ValueError("El nombre no puede ser null.")
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValueError("El nombre es obligatorio.")
        return value


class EvidenciaResponse(BaseModel):
    id: int
    verificacion_id: int
    nombre: str
    descripcion: str | None = None
    url: str | None = None
    fecha_registro: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
