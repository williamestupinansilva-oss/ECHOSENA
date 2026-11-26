import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import declarative_base, sessionmaker

from .settings import Settings, settings


def build_database_url(config: Settings) -> URL:
    """Devuelve una URL MySQL segura desde DATABASE_URL o desde DB_*.

    SQLAlchemy URL.create mantiene correctamente caracteres especiales en
    usuario/contraseña cuando se usan variables separadas.
    """
    raw_url = (
        config.DATABASE_URL.get_secret_value().strip()
        if config.DATABASE_URL is not None
        else ""
    )

    if raw_url:
        try:
            url = make_url(raw_url)
        except Exception:
            raise ValueError(
                "DATABASE_URL no tiene un formato válido; revise el valor sin imprimir credenciales."
            ) from None

        if url.drivername == "sqlite" and os.getenv("ECHOSENA_SQLITE_DEMO") == "1":
            return url
        if url.drivername != "mysql+pymysql":
            raise ValueError(
                "DATABASE_URL debe usar el controlador mysql+pymysql. SQLite solo está disponible para la demo interna."
            )
        return url

    required = {
        "DB_HOST": config.DB_HOST,
        "DB_NAME": config.DB_NAME,
        "DB_USER": config.DB_USER,
        "DB_PASSWORD": config.DB_PASSWORD,
    }
    missing = [
        name
        for name, value in required.items()
        if value is None or (isinstance(value, str) and not value.strip())
    ]
    if missing:
        missing_names = ", ".join(missing)
        raise ValueError(
            "Falta configuración de base de datos. Defina DATABASE_URL o complete: "
            f"{missing_names}."
        )

    return URL.create(
        drivername="mysql+pymysql",
        username=config.DB_USER,
        password=config.DB_PASSWORD.get_secret_value(),
        host=config.DB_HOST,
        port=config.DB_PORT,
        database=config.DB_NAME,
    )


DATABASE_URL = build_database_url(settings)

# SQL logging queda desactivado por defecto para no imprimir valores de consultas.
engine = create_engine(
    DATABASE_URL,
    echo=settings.DB_ECHO,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
