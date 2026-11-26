# EchoSena — reglas de negocio de la versión interna

Estas reglas fijan el comportamiento de la entrega interna y evitan decisiones implícitas durante la demostración.

## Roles y acceso

1. Toda cuenta creada desde el registro público nace con rol `Usuario`.
2. Solo un `Administrador` puede listar, modificar o eliminar usuarios, categorías, reportes, verificaciones y evidencias.
3. Un usuario autenticado puede consultar su perfil, crear noticias y reportar noticias.
4. El servidor es la autoridad de permisos; ocultar botones en la interfaz no se considera seguridad.
5. Un administrador no debe eliminar su propia cuenta durante una sesión activa. Si el servidor todavía no aplica esta salvaguarda en el entorno de destino, la operación debe rechazarse antes de la demostración.

## Noticias y revisión editorial

1. Una noticia nueva se crea en estado `PENDIENTE`.
2. Solo una noticia pendiente puede pasar a `PUBLICADO` o `RECHAZADO` desde la cola editorial.
3. Rechazar una noticia exige un motivo no vacío.
4. Solo las noticias `PUBLICADO` aparecen en el catálogo público.
5. Una noticia debe tener una categoría existente, título y contenido no vacíos.
6. Los adjuntos se validan por tipo y tamaño en la interfaz y vuelven a validarse en el servidor.

## Reportes y verificaciones

1. Un reporte nace en `Pendiente` y se asocia a la noticia y al usuario que lo creó.
2. Solo el administrador cambia el estado de un reporte a `Aceptado` o `Rechazado`.
3. Una verificación pertenece a una noticia existente y a un administrador.
4. Los únicos estados de verificación son `PENDIENTE`, `VERIFICADA`, `FALSA` y `RECTIFICADA`.
5. Una evidencia pertenece a una verificación existente; nombre obligatorio y URL opcional.
6. Las operaciones CRUD inválidas devuelven mensajes comprensibles y no trazas técnicas al usuario.

## Datos, respaldo y recuperación

1. Los datos de ejemplo son ficticios y solo sirven para demo/pruebas.
2. Antes de una restauración se exige confirmación mediante `CONFIRM_RESTORE=SI_RESTAURAR_ECHOSENA`.
3. Cada respaldo se guarda con fecha, checksum SHA-256 y transacción consistente (`--single-transaction`).
4. Después de restaurar se ejecutan la suite servidor y `tests/e2e_smoke.py` contra la instancia restaurada.
5. Un respaldo no se considera válido si el archivo está vacío, su checksum no coincide o el conteo de tablas no puede consultarse.

## Criterio de terminado de esta versión

La versión interna se considera demostrable cuando: el servidor inicia, `/api/health` responde, el inicio de sesión administrativo funciona, los cinco módulos administrativos se pueden consultar y mutar mediante la API, la interfaz compila, la prueba rápida E2E pasa y se conservan los resultados de pruebas junto con este documento.
