from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MedioNoticiaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    noticia_id: int
    tipo: str
    es_portada: bool
    nombre_archivo: str
    tipo_mime: str
    tamano: int
    fecha_subida: datetime
    url: str
