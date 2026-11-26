from sqlalchemy import (
    Column,
    Integer,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.config.database import Base


class Comentario(Base):

    __tablename__ = "comentarios"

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

    contenido = Column(
        Text,
        nullable=False
    )

    fecha_creacion = Column(
        DateTime,
        nullable=True
    )

    noticia = relationship(
        "Noticia",
        back_populates="comentarios"
    )

    usuario = relationship(
        "Usuario",
        back_populates="comentarios"
    )