from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class NoticiaCreate(BaseModel):
    categoria_id: int = Field(gt=0)
    titulo: str = Field(min_length=1, max_length=200)
    contenido: str = Field(min_length=1)

    model_config = ConfigDict(extra="forbid")

    @field_validator("titulo", "contenido")
    @classmethod
    def validar_texto_obligatorio(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El campo no puede estar vacío.")
        return value


class NoticiaUpdate(BaseModel):
    categoria_id: int | None = Field(default=None, gt=0)
    titulo: str | None = Field(default=None, min_length=1, max_length=200)
    contenido: str | None = Field(default=None, min_length=1)

    model_config = ConfigDict(extra="forbid")

    @field_validator("categoria_id", "titulo", "contenido", mode="before")
    @classmethod
    def rechazar_nulos_explicitos(cls, value):
        if value is None:
            raise ValueError("El campo no puede ser null.")
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValueError("El campo no puede estar vacío.")
        return value


class NoticiaEstadoUpdate(BaseModel):
    estado: Literal["PUBLICADO", "RECHAZADO"]
    motivo_rechazo: str | None = None

    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="after")
    def validar_motivo_rechazo(self):
        if self.estado == "RECHAZADO" and not (self.motivo_rechazo or "").strip():
            raise ValueError("El rechazo requiere un motivo no vacío.")
        if self.motivo_rechazo is not None:
            self.motivo_rechazo = self.motivo_rechazo.strip()
        return self


class CategoriaResumen(BaseModel):
    id: int
    nombre: str

    model_config = ConfigDict(from_attributes=True)


class UsuarioResumen(BaseModel):
    id: int
    nombre: str

    model_config = ConfigDict(from_attributes=True)


class NoticiaResponse(BaseModel):
    id: int
    usuario_id: int
    categoria_id: int
    titulo: str
    contenido: str
    estado: str
    motivo_rechazo: str | None = None
    fecha_creacion: datetime | None = None
    fecha_publicacion: datetime | None = None
    categoria: CategoriaResumen | None = None
    usuario: UsuarioResumen | None = None

    model_config = ConfigDict(from_attributes=True)
