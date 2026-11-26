from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.config.database import Base


class Evidencia(Base):

    __tablename__ = "evidencias"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    verificacion_id = Column(
        Integer,
        ForeignKey(
            "verificaciones.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    nombre = Column(
        String(255),
        nullable=False
    )

    descripcion = Column(
        Text,
        nullable=True
    )

    url = Column(
        String(500),
        nullable=True
    )

    fecha_registro = Column(
        DateTime,
        nullable=True
    )

    verificacion = relationship(
        "Verificacion",
        back_populates="evidencias"
    )