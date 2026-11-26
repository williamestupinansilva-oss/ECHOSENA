from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.config.database import Base


class Categoria(Base):

    __tablename__ = "categorias"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = Column(
        String(100),
        nullable=False,
        unique=True
    )

    descripcion = Column(
        String(255),
        nullable=True
    )

    noticias = relationship(
        "Noticia",
        back_populates="categoria"
    )