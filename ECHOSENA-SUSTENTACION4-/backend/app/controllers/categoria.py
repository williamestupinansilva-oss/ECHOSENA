# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa el modelo de categoría
from app.models.categoria import Categoria

# Importa los schemas de categoría
from app.schemas.categoria import (
    CategoriaCreate,
    CategoriaUpdate
)


# ==========================================
# OBTENER TODAS LAS CATEGORÍAS
# ==========================================
def obtener_categorias(
    db: Session
):
    return db.query(Categoria).all()


# ==========================================
# OBTENER UNA CATEGORÍA POR ID
# ==========================================
def obtener_categoria(
    db: Session,
    categoria_id: int
):
    return db.query(Categoria).filter(
        Categoria.id == categoria_id
    ).first()


# ==========================================
# CREAR UNA CATEGORÍA
# ==========================================
def crear_categoria(
    db: Session,
    datos: CategoriaCreate
):
    categoria = Categoria(
        nombre=datos.nombre,
        descripcion=datos.descripcion
    )

    db.add(categoria)
    db.commit()
    db.refresh(categoria)

    return categoria


# ==========================================
# ACTUALIZAR UNA CATEGORÍA
# ==========================================
def actualizar_categoria(
    db: Session,
    categoria_id: int,
    datos: CategoriaUpdate
):
    categoria = obtener_categoria(
        db,
        categoria_id
    )

    if categoria is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(categoria, campo, valor)

    db.commit()
    db.refresh(categoria)

    return categoria


# ==========================================
# ELIMINAR UNA CATEGORÍA
# ==========================================
def eliminar_categoria(
    db: Session,
    categoria_id: int
):
    categoria = obtener_categoria(
        db,
        categoria_id
    )

    if categoria is None:
        return None

    db.delete(categoria)
    db.commit()

    return categoria