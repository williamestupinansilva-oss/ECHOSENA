"""Semilla ORM para la demo SQLite interna; no se usa en producción."""
from datetime import datetime
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
os.environ.setdefault('JWT_SECRET', 'demo-only-secret-that-is-long-enough-0123456789')
os.environ.setdefault('DATABASE_URL', 'sqlite:////tmp/echosena_demo.sqlite3')
os.environ.setdefault('ECHOSENA_SQLITE_DEMO', '1')

import bcrypt
import secrets
from sqlalchemy.orm import Session
from app.config.database import Base, engine
from app.models import Usuario, Categoria, Noticia, Comentario, Reporte, Verificacion, Evidencia

def hash_password(value: str) -> str:
    return bcrypt.hashpw(value.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
now = datetime.utcnow()
with Session(engine) as db:
    demo_hash = hash_password('DemoUsuario2026!')
    usuarios = [Usuario(nombre=f'{name} Demo', correo=f'{mail}@echosena.example.com', password=demo_hash, rol='Usuario', fecha_creacion=now) for name, mail in [('Ana Torres','ana.torres'),('Bruno Mesa','bruno.mesa'),('Camila Rios','camila.rios'),('Diego Pardo','diego.pardo'),('Elena Gil','elena.gil')]]
    admin_password = os.environ.get('ECHOSENA_DEMO_ADMIN_PASSWORD') or secrets.token_urlsafe(18)
    admin = Usuario(nombre='Administrador Demo', correo='admin.demo@echosena.example.com', password=hash_password(admin_password), rol='Administrador', fecha_creacion=now)
    db.add_all(usuarios + [admin])
    categorias = [Categoria(nombre=f'[DEMO] {n}', descripcion='Categoría ficticia para pruebas internas.') for n in ['Ciencia y tecnologia','Alfabetizacion digital','Comunidad','Ambiente','Educación']]
    db.add_all(categorias)
    db.flush()
    noticias = [Noticia(usuario_id=usuarios[i].id, categoria_id=categorias[i].id, titulo=f'[FICTICIA] {title}', contenido='Contenido sintético de demostración. No describe hechos reales.', estado='PUBLICADO', fecha_creacion=now, fecha_publicacion=now) for i, title in enumerate(['Laboratorio escolar de sensores','Taller de navegación segura','Asamblea de participación local','Huerta comunitaria de prueba','Club de lectura experimental'])]
    noticias += [Noticia(usuario_id=usuarios[0].id, categoria_id=categorias[1].id, titulo='[FICTICIA] Aporte pendiente de revisión', contenido='Contenido sintético para la cola administrativa.', estado='PENDIENTE', fecha_creacion=now)]
    db.add_all(noticias)
    db.flush()
    db.add_all([Comentario(noticia_id=noticias[i].id, usuario_id=usuarios[(i+1)%5].id, contenido='Comentario ficticio de la demo.', fecha_creacion=now) for i in range(5)])
    db.add_all([Reporte(noticia_id=noticias[i].id, usuario_id=usuarios[(i+1)%5].id, motivo='Reporte ficticio para seguimiento.', estado=['Pendiente','Aceptado','Rechazado','Pendiente','Pendiente'][i], fecha_reporte=now) for i in range(5)])
    verificaciones = [Verificacion(noticia_id=noticias[i].id, usuario_id=usuarios[i].id, estado=['VERIFICADA','PENDIENTE','FALSA','RECTIFICADA','VERIFICADA'][i], observaciones='Observación ficticia de revisión.', fecha_verificacion=now) for i in range(5)]
    db.add_all(verificaciones)
    db.flush()
    db.add_all([Evidencia(verificacion_id=verificaciones[i].id, nombre=f'Evidencia sintética {i+1}', descripcion='Fuente ficticia para la demo.', url=f'https://echosena.invalid/demo/{i+1}', fecha_registro=now) for i in range(5)])
    db.commit()
    print('Demo SQLite creada: 6 usuarios (incluye administrador temporal), 5 categorías, 6 noticias, 5 comentarios, 5 reportes, 5 verificaciones y 5 evidencias.')
    print('Administrador temporal creado para esta ejecución: admin.demo@echosena.example.com')
    print('Contraseña temporal (no se guarda en el proyecto):', admin_password)
