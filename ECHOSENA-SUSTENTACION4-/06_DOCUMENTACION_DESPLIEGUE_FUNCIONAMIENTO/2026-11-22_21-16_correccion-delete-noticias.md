# 2026-11-22 — Corrección de DELETE de noticias y cobertura CRUD

- **Fecha y hora:** 22 de noviembre de 2026, 21:16–21:17, zona horaria UTC−05:00.
- **Versión / entorno:** copia de trabajo aislada derivada de `/tmp/echosena_reference_latest.zip` (SHA-256 `318e6bb6e1b1ab15e1d951fa96a536a333f6d8a70688f4e2eb59afa995405ccb`); sandbox de desarrollo. Sin commit Git confirmado.
- **Objetivo:** completar pruebas CRUD pendientes de la API y corregir el defecto observado al eliminar una noticia.
- **Autorización / decisiones relacionadas:** el usuario autorizó añadir pruebas en siete módulos, ejecutar Pytest y compilación en un entorno temporal; después autorizó editar únicamente `backend/app/routes/noticias.py` para corregir la respuesta de borrado y ejecutar las comprobaciones; finalmente autorizó esta bitácora. No se cambiaron las reglas de dominio pendientes.
- **Trabajo realizado:**
  1. Se crearon/actualizaron pruebas de API para usuarios, noticias, comentarios, categorías, reportes, verificaciones y evidencias, con datos sintéticos y SQLite en memoria.
  2. La primera ejecución identificó dos expectativas/datos inadecuados en las pruebas. Se ajustaron los tests: el acceso a una noticia pendiente ajena se prueba según la respuesta 404 que usa la ruta para ocultar el recurso; el correo de prueba se cambió por un dominio que supera la validación Pydantic.
  3. Una prueba reprodujo `ResponseValidationError`/`DetachedInstanceError` en `DELETE /api/noticias/{id}`: el endpoint devolvía un ORM eliminado cuyo modelo de respuesta intentaba cargar después las relaciones `categoria` y `usuario`.
  4. En `backend/app/routes/noticias.py`, la ruta obtiene la noticia con el administrador autenticado, construye `NoticiaResponse` mientras la sesión y las relaciones están disponibles, y luego llama al controlador para eliminarla. Se conserva la ruta y el modelo de respuesta existentes.
  5. Se creó este registro; no se reescribieron bitácoras previas.
- **Archivos o componentes afectados:**
  - `backend/app/routes/noticias.py`
  - `backend/tests/test_categoria.py` (nuevo)
  - `backend/tests/test_comentario.py`
  - `backend/tests/test_evidencia.py` (nuevo)
  - `backend/tests/test_noticia.py`
  - `backend/tests/test_reporte.py` (nuevo)
  - `backend/tests/test_usuario.py`
  - `backend/tests/test_verificacion.py` (nuevo)
  - `06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/2026-11-22_21-16_correccion-delete-noticias.md` (nuevo)
- **Comprobaciones y resultados:**
  - Entorno temporal: `/tmp/echosena-test-venv`, con dependencias instaladas desde `backend/requirements.txt`; no se modificó el archivo de dependencias del proyecto.
  - `PYTHONPATH=. /tmp/echosena-test-venv/bin/python -m pytest -q`: **28 passed**, una advertencia.
  - `/tmp/echosena-test-venv/bin/python -m compileall -q app tests`: **aprobado**.
  - El fallo original del borrado se reprodujo en la prueba de integración con SQLite y dejó de ocurrir en la ejecución final completa.
  - La comparación del árbol `backend/app` confirmó que la única modificación de código de producto es `backend/app/routes/noticias.py`; las demás modificaciones de backend están limitadas a pruebas.
- **Estado:** completado en la copia aislada.
- **Impacto y límites:** no hubo cambios de frontend, modelos, esquemas de base de datos, migraciones, configuración, datos persistentes ni despliegue. No se conectó MySQL ni se modificó una base compartida. La evidencia se limita a pruebas de API con SQLite en memoria y datos ficticios; no equivale a prueba real con MySQL ni a E2E en navegador. Persisten las decisiones de dominio pendientes documentadas en `DOCUMENTOS_Y_VIGENCIA.md`.
- **Advertencia:** Starlette marca como deprecado el uso de `httpx` con `starlette.testclient` y recomienda `httpx2`; no se cambió ninguna dependencia por estar fuera del alcance autorizado.
- **Pendientes / siguiente paso:** ejecutar pruebas con MySQL o E2E solo cuando exista autorización y entorno específico. No se hizo despliegue.
- **Costo:** no se contrató ningún servicio ni se realizó pago; no se determinó un costo monetario adicional.

## Documentación técnica relacionada

- [CRUD y verificación de la API backend](../03_DOCUMENTACION_DESARROLLO/backend_DOCS/CRUD_Y_VERIFICACION_API.md): causa, corrección y alcance del endpoint DELETE.
- [Pruebas CRUD del backend](../03_DOCUMENTACION_DESARROLLO/test_DOCS/PRUEBAS_CRUD_BACKEND.md): cobertura, comandos, resultados y límites de verificación.
