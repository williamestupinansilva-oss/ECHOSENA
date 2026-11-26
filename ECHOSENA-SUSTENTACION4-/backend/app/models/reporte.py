from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.config.database import Base


class Reporte(Base):
    __tablename__ = "reportes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    noticia_id = Column(Integer, ForeignKey("noticias.id", ondelete="CASCADE"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
    motivo = Column(Text, nullable=False)
    estado = Column(String(20), nullable=False, default="Pendiente")
    fecha_reporte = Column(DateTime, nullable=True)

    noticia = relationship("Noticia", back_populates="reportes")
    usuario = relationship("Usuario", back_populates="reportes")
