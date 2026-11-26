# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa el modelo de imágenes de noticias
from app.models.imagen_noticia import ImagenNoticia

# Importa el schema para crear imágenes
from app.schemas.imagen_noticia import ImagenNoticiaCreate


# ==========================================
# OBTENER TODAS LAS IMÁGENES DE UNA NOTICIA
# ==========================================
def obtener_imagenes_por_noticia(
    db: Session,
    noticia_id: int
):
    return db.query(ImagenNoticia).filter(
        ImagenNoticia.noticia_id == noticia_id
    ).all()


# ==========================================
# OBTENER UNA IMAGEN POR ID
# ==========================================
def obtener_imagen(
    db: Session,
    imagen_id: int
):
    return db.query(ImagenNoticia).filter(
        ImagenNoticia.id == imagen_id
    ).first()


# ==========================================
# CREAR UNA IMAGEN
# ==========================================
def crear_imagen(
    db: Session,
    datos: ImagenNoticiaCreate
):
    imagen = ImagenNoticia(
        noticia_id=datos.noticia_id,
        nombre_archivo=datos.nombre_archivo,
        ruta_archivo=datos.ruta_archivo,
        tipo_mime=datos.tipo_mime,
        tamano=datos.tamano
    )

    db.add(imagen)
    db.commit()
    db.refresh(imagen)

    return imagen


# ==========================================
# ELIMINAR UNA IMAGEN
# ==========================================
def eliminar_imagen(
    db: Session,
    imagen_id: int
):
    imagen = obtener_imagen(
        db,
        imagen_id
    )

    if imagen is None:
        return None

    db.delete(imagen)
    db.commit()

    return imagen