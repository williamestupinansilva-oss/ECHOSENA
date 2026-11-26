from pathlib import Path

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # Define DATABASE_URL o, alternativamente, las variables DB_*.
    # Si ambas formas están configuradas, DATABASE_URL tiene prioridad.
    DATABASE_URL: SecretStr | None = None

    DB_HOST: str | None = None
    DB_PORT: int = 3306
    DB_NAME: str | None = None
    DB_USER: str | None = None
    DB_PASSWORD: SecretStr | None = None
    DB_ECHO: bool = False
    ECHOSENA_MEDIA_DIR: str | None = None

    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_MINUTES: int = 30

    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000

    @field_validator("JWT_SECRET")
    @classmethod
    def validar_secreto_jwt(cls, value: str) -> str:
        if len(value.encode("utf-8")) < 32:
            raise ValueError("JWT_SECRET debe tener al menos 32 bytes.")
        if value.lower().startswith("reemplace_por_"):
            raise ValueError("Reemplace el marcador de JWT_SECRET por un secreto privado aleatorio.")
        return value

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
