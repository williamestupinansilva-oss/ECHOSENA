"""Crea o actualiza el administrador de demo usando variables de entorno efímeras."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import bcrypt
from sqlalchemy.orm import Session

from app.config.database import engine
from app.models.usuario import Usuario

correo = os.getenv("ECHOSENA_ADMIN_EMAIL", "admin.demo@echosena.example.com")
nombre = os.getenv("ECHOSENA_ADMIN_NAME", "Administrador Demo")
password = os.getenv("ECHOSENA_ADMIN_PASSWORD")
if not password:
    raise SystemExit("Falta ECHOSENA_ADMIN_PASSWORD. Defínala solo en la terminal y no la guardes en archivos.")
if len(password.encode("utf-8")) > 72:
    raise SystemExit("La contraseña supera el límite de 72 bytes de bcrypt.")

with Session(engine) as db:
    account = db.query(Usuario).filter(Usuario.correo == correo).first()
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8")
    if account is None:
        account = Usuario(nombre=nombre, correo=correo, password=hashed, rol="Administrador")
        db.add(account)
    else:
        account.nombre = nombre
        account.password = hashed
        account.rol = "Administrador"
    db.commit()
    print(f"Administrador listo: {correo}")
    print("La contraseña solo se tomó desde la variable de entorno de esta ejecución.")
