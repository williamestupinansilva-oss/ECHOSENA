import os

# Valores exclusivos de pruebas; el motor MySQL de la aplicación no se conecta
# porque cada test reemplaza la dependencia get_db con SQLite en memoria.
os.environ.setdefault("DB_HOST", "127.0.0.1")
os.environ.setdefault("DB_PORT", "3306")
os.environ.setdefault("DB_NAME", "echosena_test")
os.environ.setdefault("DB_USER", "unused")
os.environ.setdefault("DB_PASSWORD", "unused")
os.environ.setdefault("JWT_SECRET", "test-only-secret-not-for-production")
