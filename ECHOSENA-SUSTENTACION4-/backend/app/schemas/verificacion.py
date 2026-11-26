from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class VerificacionCreate(BaseModel):
    noticia_id: int = Field(gt=0)
    observaciones: str | None = None

    model_config = ConfigDict(extra="forbid")


class VerificacionUpdate(BaseModel):
    estado: Literal["PENDIENTE", "VERIFICADA", "FALSA", "RECTIFICADA"] | None = None
    observaciones: str | None = None

    model_config = ConfigDict(extra="forbid")


class VerificacionResponse(BaseModel):
    id: int
    noticia_id: int
    usuario_id: int
    estado: str
    observaciones: str | None = None
    fecha_verificacion: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
