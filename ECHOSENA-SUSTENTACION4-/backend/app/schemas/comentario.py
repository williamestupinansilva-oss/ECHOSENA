from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ComentarioCreate(BaseModel):
    noticia_id: int = Field(gt=0)
    contenido: str = Field(min_length=1)

    model_config = ConfigDict(extra="forbid")

    @field_validator("contenido")
    @classmethod
    def validar_contenido(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El contenido no puede estar vacío.")
        return value


class ComentarioUpdate(BaseModel):
    contenido: str = Field(min_length=1)

    model_config = ConfigDict(extra="forbid")

    @field_validator("contenido")
    @classmethod
    def validar_contenido(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El contenido no puede estar vacío.")
        return value


class ComentarioResponse(BaseModel):
    id: int
    noticia_id: int
    usuario_id: int
    contenido: str
    fecha_creacion: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
