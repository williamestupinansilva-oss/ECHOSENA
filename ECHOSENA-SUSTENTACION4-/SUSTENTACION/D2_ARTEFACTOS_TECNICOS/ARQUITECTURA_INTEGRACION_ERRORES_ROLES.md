# D2 — Artefactos técnicos

## Arquitectura

```text
Navegador → React/Vite → Fetch API → FastAPI → SQLAlchemy/PyMySQL → MySQL
```

## Evidencias

- `frontend/src/App.jsx`: flujos públicos, Usuario, Administrador y Centro de gestión.
- `frontend/src/services/api.js`: solicitudes HTTP.
- `backend/app/main.py`: API, comprobación de disponibilidads y handlers globales.
- `backend/app/routes/`: autorización y CRUD.
- `database/schema.sql`: estructura y relaciones.
- `backend/tests/`: 28 pruebas aprobadas.
- `backend/tests/e2e_smoke.py`: prueba E2E rápida contra instancia real.

## Manejo de errores

Se cubren validaciones, autenticación, autorización, recursos inexistentes, conflictos y fallos inesperados con mensajes generales en español. La interfaz no recibe trazas técnicas.

## Roles

El registro crea `Usuario`; el `Administrador` se provisiona controladamente. El servidor es la autoridad de permisos y protege el CRUD administrativo.

## Estado

La integración interna fue comprobada. La validación de Docker/MySQL del equipo y producción queda registrada como actividad de implantación, no como evidencia ya realizada en el sandbox.
