from sqlalchemy import Column, DateTime, Integer, String, func
from sqlalchemy.orm import relationship

from app.config.database import Base


class Usuario(Base):

    __tablename__ = "usuarios"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = Column(
        String(100),
        nullable=False
    )

    correo = Column(
        String(150),
        nullable=False,
        unique=True
    )

    password = Column(
        String(255),
        nullable=False
    )

    rol = Column(
        String(20),
        nullable=False,
        default="Usuario"
    )

    fecha_creacion = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    noticias = relationship(
        "Noticia",
        back_populates="usuario",
        passive_deletes=True
    )

    comentarios = relationship(
        "Comentario",
        back_populates="usuario",
        passive_deletes=True
    )

    reportes = relationship(
        "Reporte",
        back_populates="usuario",
        passive_deletes=True
    )

    verificaciones = relationship(
        "Verificacion",
        back_populates="usuario",
        passive_deletes=True
    )