# Pruebas CRUD del backend

**Fecha de ejecución:** 22 de noviembre de 2026, UTC−05:00  
**Entorno:** copia aislada del proyecto, Python 3.12, entorno temporal `/tmp/echosena-test-venv`, SQLite en memoria y datos sintéticos. No se usó MySQL.  
**Bitácora:** [corrección de DELETE de noticias y cobertura CRUD](../../06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/2026-11-22_21-16_correccion-delete-noticias.md).  
**Descripción de backend:** [CRUD y verificación de la API](../backend_DOCS/CRUD_Y_VERIFICACION_API.md).

## Cobertura incorporada

Se añadieron o completaron pruebas en estos módulos:

- `backend/tests/test_usuario.py`: lectura y actualización del perfil propio; CRUD administrativo; protección del rol y ausencia de contraseña en respuestas.
- `backend/tests/test_noticia.py`: creación, edición, propiedad, categoría existente, visibilidad, moderación, rechazo con motivo, publicación, borrado administrativo y recursos inexistentes.
- `backend/tests/test_comentario.py`: consulta, creación, edición y borrado; identidad derivada del token y restricciones de propiedad.
- `backend/tests/test_categoria.py`: lectura pública y CRUD administrativo.
- `backend/tests/test_reporte.py`: alta asociada a noticia publicada, identidad derivada del token y revisión/eliminación administrativa.
- `backend/tests/test_verificacion.py`: CRUD administrativo y validación de noticia existente.
- `backend/tests/test_evidencia.py`: CRUD administrativo y validación de verificación existente.

En total se añadieron 11 funciones de prueba; junto con las pruebas preexistentes, la suite final ejecutó 28 casos.

## Comandos y resultados

Desde `backend/`, con el entorno temporal:

```bash
PYTHONPATH=. /tmp/echosena-test-venv/bin/python -m pytest -q
/tmp/echosena-test-venv/bin/python -m compileall -q app tests
```

Resultado final observado: **28 passed**, una advertencia de deprecación de Starlette sobre el uso de `httpx` con `starlette.testclient`; `compileall` terminó correctamente. La advertencia se registró, pero no se cambió ninguna dependencia.

La primera ejecución detectó una prueba que esperaba 403 cuando la ruta devuelve 404 para ocultar noticias pendientes ajenas, y un correo sintético bajo un dominio reservado que Pydantic rechazó. Se corrigieron esos datos/expectativas de prueba. La prueba de borrado reprodujo además el error de serialización documentado en [CRUD y verificación de la API](../backend_DOCS/CRUD_Y_VERIFICACION_API.md); tras corregir la ruta, toda la suite pasó.

## Límites

Las pruebas acceden a la API FastAPI con TestClient y una base SQLite en memoria. No verifican conectividad ni compatibilidad real con MySQL, migraciones, persistencia, frontend, E2E en navegador, servicios compartidos ni despliegue. Las decisiones de dominio pendientes no se usaron como supuestos nuevos.

## Revalidación final — 25 de noviembre de 2026

La ejecución vigente terminó con **28 passed**. Además de la suite backend, se ejecutaron `compileall`, `npm run build` y `backend/tests/e2e_smoke.py`; todos terminaron correctamente. El recorrido de navegador complementario cubrió Usuario y Administrador, publicación editorial y navegación del Centro de gestión.

