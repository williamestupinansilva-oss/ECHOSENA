# Verificación de funcionamiento interno

## Servicios activos

- Frontend Vite: `http://127.0.0.1:5173` dentro del sandbox.
- Backend FastAPI: `http://127.0.0.1:8000` dentro del sandbox.
- URL de forwarding visual de esta sesión: `https://5173-imyoag4clq1iu9h7989i9-9787fe9f.us5.manus.computer/`

## Evidencia de verificación

- `GET /` respondió `EchoSena API funcionando`, versión `1.1.0`.
- `GET /api/noticias/` devolvió las noticias ficticias publicadas.
- La cuenta administrativa temporal inició sesión correctamente.
- El panel mostró 6 usuarios, 5 reportes, 5 verificaciones y 5 evidencias.
- El navegador mostró la cola de revisión con 1 noticia pendiente.
- Pruebas backend: 28 aprobadas.
- Build frontend: aprobado con Vite.

## Datos de demostración

La ejecución usada para esta verificación creó una base SQLite temporal en `/tmp`. La contraseña del administrador se suministró mediante una variable de entorno efímera y no se incluye en el ZIP ni en el repositorio. Los datos son ficticios y los correos usan `example.com` para pasar la validación de correo sin representar cuentas reales.

## Limitaciones

No se pudo verificar MySQL real porque el servicio MySQL no está instalado/activo en este sandbox. El proyecto mantiene MySQL como configuración por defecto y el modo SQLite está protegido por la bandera explícita `ECHOSENA_SQLITE_DEMO=1`, únicamente para la demo interna. El almacenamiento multimedia local no es durable para producción. No se realizó despliegue público ni se probaron proveedores externos.

## Configuración Docker añadida

Se añadieron `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, archivos `.dockerignore` y `backend/scripts/create_admin.py`. Compose define MySQL 8.4, FastAPI y Vite; MySQL ejecuta `schema.sql` y `seed.sql` cuando el volumen es nuevo; el Administrador temporal se crea después con una variable de entorno efímera.

El YAML, los Dockerfiles, los scripts Python y el build frontend fueron revisados. En este sandbox no está instalado Docker Engine, por lo que no fue posible ejecutar `docker compose build` ni levantar contenedores reales aquí. El arranque que sí se verificó fue el equivalente interno con FastAPI, Vite y una base temporal. El manual `MANUAL_ARRANQUE_SUPER_DETALLADO.md` explica el procedimiento Docker y cómo comprobarlo en un equipo con Docker Desktop o Docker Engine.
