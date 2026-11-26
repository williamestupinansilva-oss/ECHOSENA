from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ReporteCreate(BaseModel):
    noticia_id: int = Field(gt=0)
    motivo: str = Field(min_length=1)

    model_config = ConfigDict(extra="forbid")

    @field_validator("motivo")
    @classmethod
    def validar_motivo(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El motivo no puede estar vacío.")
        return value


class ReporteUpdate(BaseModel):
    estado: Literal["Pendiente", "Aceptado", "Rechazado"]

    model_config = ConfigDict(extra="forbid")


class ReporteResponse(BaseModel):
    id: int
    noticia_id: int
    usuario_id: int | None = None
    motivo: str
    estado: str
    fecha_reporte: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
