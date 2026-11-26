import os

import pytest
from pydantic import ValidationError

# La configuración global del módulo se construye al importarse. Estos valores
# son marcadores locales de prueba; las pruebas no abren una conexión MySQL.
os.environ.setdefault("JWT_SECRET", "test-only-secret-that-is-long-enough-0123456789")
os.environ.setdefault("DATABASE_URL", "mysql+pymysql://test_user:test_password@127.0.0.1:3306/echosena_test")

from sqlalchemy.engine import URL

from app.config.database import build_database_url, engine
from app.config.settings import Settings


def make_settings(**overrides):
    values = {
        "_env_file": None,
        "JWT_SECRET": "test-only-secret-that-is-long-enough-0123456789",
        "DATABASE_URL": None,
        "DB_HOST": "db.example.test",
        "DB_PORT": 3307,
        "DB_NAME": "echosena_test",
        "DB_USER": "app_user",
        "DB_PASSWORD": "test-password",
    }
    values.update(overrides)
    return Settings(**values)


def test_db_fields_build_mysql_url_and_preserve_special_characters():
    config = make_settings(
        DB_USER="app@user",
        DB_PASSWORD="p@ss:/word",
    )

    url = build_database_url(config)

    assert isinstance(url, URL)
    assert url.drivername == "mysql+pymysql"
    assert url.username == "app@user"
    assert url.password == "p@ss:/word"
    assert url.host == "db.example.test"
    assert url.port == 3307
    assert url.database == "echosena_test"
    assert "p@ss:/word" not in url.render_as_string(hide_password=True)


def test_database_url_takes_precedence_over_db_fields():
    config = make_settings(
        DATABASE_URL="mysql+pymysql://url_user:secret%21@db-url.test:3308/url_db",
        DB_HOST="ignored.test",
        DB_NAME="ignored_db",
        DB_USER="ignored_user",
        DB_PASSWORD="ignored_password",
    )

    url = build_database_url(config)

    assert url.drivername == "mysql+pymysql"
    assert url.username == "url_user"
    assert url.password == "secret!"
    assert url.host == "db-url.test"
    assert url.port == 3308
    assert url.database == "url_db"


def test_missing_database_configuration_has_actionable_error():
    config = make_settings(
        DB_HOST=None,
        DB_NAME=None,
        DB_USER=None,
        DB_PASSWORD=None,
    )

    try:
        build_database_url(config)
    except ValueError as error:
        assert "DATABASE_URL" in str(error)
        assert "DB_HOST" in str(error)
        assert "DB_PASSWORD" in str(error)
    else:
        raise AssertionError("Se esperaba un error de configuración incompleta.")


def test_database_url_rejects_non_mysql_driver():
    config = make_settings(DATABASE_URL="postgresql://user:pass@localhost:5432/db")

    try:
        build_database_url(config)
    except ValueError as error:
        assert "mysql+pymysql" in str(error)
    else:
        raise AssertionError("Se esperaba rechazar un controlador que no es MySQL.")


def test_engine_is_created_without_sql_echo_by_default():
    assert engine.dialect.name == "mysql"
    assert engine.echo is False


def test_jwt_secret_rejects_short_values():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, JWT_SECRET="too-short")
