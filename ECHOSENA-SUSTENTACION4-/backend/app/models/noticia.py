from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.config.database import Base


class Noticia(Base):
    __tablename__ = "noticias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id", ondelete="RESTRICT"), nullable=False)
    titulo = Column(String(200), nullable=False)
    contenido = Column(Text, nullable=False)
    estado = Column(String(20), nullable=False, default="PENDIENTE")
    motivo_rechazo = Column(Text, nullable=True)
    fecha_creacion = Column(DateTime, nullable=False, server_default=func.now())
    fecha_publicacion = Column(DateTime, nullable=True)

    usuario = relationship("Usuario", back_populates="noticias")
    categoria = relationship("Categoria", back_populates="noticias")
    imagenes = relationship("ImagenNoticia", back_populates="noticia", passive_deletes=True)
    medios = relationship("MedioNoticia", back_populates="noticia", passive_deletes=True)
    comentarios = relationship("Comentario", back_populates="noticia", passive_deletes=True)
    reportes = relationship("Reporte", back_populates="noticia", passive_deletes=True)
    verificaciones = relationship("Verificacion", back_populates="noticia", passive_deletes=True)