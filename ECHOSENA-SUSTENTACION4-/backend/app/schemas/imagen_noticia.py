from datetime import datetime
from pathlib import PurePath

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator


class ImagenNoticiaCreate(BaseModel):
    noticia_id: int = Field(gt=0)
    nombre_archivo: str = Field(min_length=1, max_length=255)
    ruta_archivo: str = Field(min_length=1, max_length=500)
    tipo_mime: str = Field(min_length=1, max_length=100)
    tamano: int = Field(ge=0)

    model_config = ConfigDict(extra="forbid")

    @field_validator("nombre_archivo", "ruta_archivo", "tipo_mime")
    @classmethod
    def validar_texto(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El campo no puede estar vacío.")
        return value

    @field_validator("nombre_archivo")
    @classmethod
    def validar_nombre_seguro(cls, value: str) -> str:
        if PurePath(value).name != value or "/" in value or "\\" in value:
            raise ValueError("El nombre de archivo no debe incluir rutas.")
        return value

    @field_validator("tipo_mime")
    @classmethod
    def validar_mime_imagen(cls, value: str) -> str:
        if not value.lower().startswith("image/"):
            raise ValueError("El tipo MIME debe corresponder a una imagen.")
        return value.lower()


class ImagenNoticiaResponse(BaseModel):
    id: int
    noticia_id: int
    nombre_archivo: str
    ruta_archivo: str
    url: str | None = Field(default=None, validation_alias=AliasChoices("url", "ruta_archivo"))
    tipo_mime: str
    tamano: int
    fecha_subida: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
