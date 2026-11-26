from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import relationship

from app.config.database import Base


class MedioNoticia(Base):
    __tablename__ = "medios_noticia"

    id = Column(Integer, primary_key=True, autoincrement=True)
    noticia_id = Column(
        Integer,
        ForeignKey("noticias.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    tipo = Column(String(10), nullable=False)
    es_portada = Column(Boolean, nullable=False, default=False, server_default="0")
    nombre_archivo = Column(String(255), nullable=False)
    archivo_guardado = Column(String(80), nullable=False, unique=True)
    tipo_mime = Column(String(100), nullable=False)
    tamano = Column(Integer, nullable=False)
    fecha_subida = Column(DateTime, nullable=False, server_default=func.current_timestamp())

    noticia = relationship("Noticia", back_populates="medios")
