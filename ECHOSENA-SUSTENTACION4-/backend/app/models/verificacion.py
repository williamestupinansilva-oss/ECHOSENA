from sqlalchemy import (
    Column,
    Integer,
    Text,
    String,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.config.database import Base


class Verificacion(Base):

    __tablename__ = "verificaciones"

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

    usuario_id = Column(
        Integer,
        ForeignKey(
            "usuarios.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    estado = Column(
        String(20),
        nullable=False,
        default="PENDIENTE"
    )

    observaciones = Column(
        Text,
        nullable=True
    )

    fecha_verificacion = Column(
        DateTime,
        nullable=True
    )

    noticia = relationship(
        "Noticia",
        back_populates="verificaciones"
    )

    usuario = relationship(
        "Usuario",
        back_populates="verificaciones"
    )

    evidencias = relationship(
        "Evidencia",
        back_populates="verificacion",
        passive_deletes=True
    )