from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.config.database import Base


class ImagenNoticia(Base):

    __tablename__ = "imagenes_noticia"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    noticia_id = Column(
        Integer,
        ForeignKey(
            "noticias.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    nombre_archivo = Column(
        String(255),
        nullable=False
    )

    ruta_archivo = Column(
        String(500),
        nullable=False
    )

    tipo_mime = Column(
        String(100),
        nullable=False
    )

    tamano = Column(
        Integer,
        nullable=False
    )

    fecha_subida = Column(
        DateTime,
        nullable=True
    )

    noticia = relationship(
        "Noticia",
        back_populates="imagenes"
    )