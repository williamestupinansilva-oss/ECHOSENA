# TODO — carga multimedia, vistas por rol y base de datos (v5–v6)

Estados: **Implementado en código** significa que el flujo aparece en el código y tiene verificación indicada; no equivale a prueba E2E interactiva, despliegue o aceptación final del checklist.

## Subida real de imágenes y video — Implementado en código; E2E pendiente

El Usuario autenticado puede adjuntar a una noticia propia en estado `PENDIENTE` hasta cinco imágenes JPEG/JPG, PNG o WebP de máximo 5 MiB cada una y hasta un video MP4 o WebM de máximo 50 MiB. Puede elegir una imagen de portada; una noticia tiene como máximo una portada y un video nunca puede serlo. Si adjunta imágenes, la primera queda como portada por defecto; el usuario puede elegir otra. El formulario exige seleccionar una categoría existente y el backend comprueba que exista. Se validan extensión, MIME declarado, firma binaria inicial, tamaño, cantidad, unicidad de portada, propiedad y estado. La API almacena los bytes en filesystem privado configurable y la metadata en BD. Las pruebas automatizadas se ejecutaron con SQLite y archivos de prueba; no decodifican medios reales ni prueban la UI de carga de forma interactiva.

## Privacidad y moderación — Implementado en código; E2E pendiente

Los adjuntos no públicos solo pueden consultarlos su autor y el Administrador; el público solo consulta medios de noticias `PUBLICADO`. Las reglas se verifican en el backend y las pruebas API/SQLite cubren permisos principales. Falta recorrer con navegador los flujos completos de Usuario y Administrador, incluida la revisión y publicación.

## Interfaz Usuario — Implementada en código; prueba manual pendiente

La interfaz ofrece registro como Usuario, login/logout, noticias públicas, búsqueda/filtros, propuesta con categoría obligatoria, selección y previsualización de archivos, elección de portada, estado de carga/reintento y “Mis aportes”. La actualización de base de datos añade a `database/seed.sql` un conjunto ficticio `[DEMO]` para desarrollo y pruebas; sus categorías no han sido aprobadas como catálogo del producto y deben reemplazarse por las acordadas antes de usar contenido real. La verificación MySQL de esta actualización se registra al final de este archivo y en la bitácora.

## Interfaz Administrador — Implementada en código; provisión y E2E pendientes

La interfaz implementa cola de noticias pendientes, consulta de adjuntos, elección de portada y publicación/rechazo con motivo obligatorio. El autorregistro no asigna rol Administrador. No se aprovisionó una cuenta Admin ni se recorrió un flujo completo en navegador; el primer Admin debe crearse por un procedimiento controlado.

## Esquema, migración y almacenamiento — esquema y fixture probadas; base real pendiente

`database/schema.sql` define las nueve tablas y se aplicó a una base MySQL 8.0.46 vacía en el sandbox. Las migraciones `20261122_01` y `20261122_02` se ejecutaron en orden sobre una fixture sintética que representaba el estado anterior, y se comprobó la conservación de filas. No se aplicaron a una copia real de una base del equipo. Los archivos usan `ECHOSENA_MEDIA_DIR` (por defecto `backend/media/noticias`); la persistencia durable de producción, backup y retención siguen pendientes.

## Documentación de interfaz y costo — Actualizada

La documentación describe roles, límites, seguridad, costo y pendientes. El costo incremental de código/demo local se registra como COP 0; el presupuesto COP 100.000 sigue siendo una propuesta no contratada y el hosting/almacenamiento duradero no está cotizado.

## Evidencia ejecutada en v5

- Backend: **17 pruebas aprobadas** con SQLite y archivos de prueba; una advertencia deprecada `Starlette/httpx`.
- `python -m compileall -q app tests`: aprobado.
- `npm run build`: aprobado con Vite 7.3.6.
- Smoke integrado local: frontend Vite, proxy `/api`, FastAPI y MySQL 8.0.46 conectados; las rutas proxificadas de categorías y noticias respondieron HTTP 200 con `[]` desde una base vacía.
- `database/schema.sql`: aplicado a la base local nueva; nueve tablas visibles.
- Migración sobre base existente, E2E interactivo, datos iniciales, cuenta Administrador, despliegue y almacenamiento duradero: pendientes.


## Actualización de base de datos y seeds — comprobada en sandbox

- `schema.sql`: aplicado en MySQL 8.0.46 recién instalado; 9 tablas, `utf8mb4`/`utf8mb4_unicode_ci` e índice/FK de medios comprobados.
- `seed.sql`: dataset ficticio de 2 usuarios, 2 categorías `[DEMO]`, 3 noticias, 1 comentario y 1 reporte; ejecutado dos veces sin duplicar filas. No crea Administrador, credenciales utilizables ni metadatos de archivos inexistentes.
- Migraciones `20261122_01` y `20261122_02`: preservaron filas sintéticas preexistentes y crearon/corrigieron las estructuras esperadas en fixture aislada. No se modificaron los archivos de migración.
- Backend: 17 pruebas aprobadas con 1 advertencia de deprecación; `compileall` aprobado. Frontend: build Vite 7.3.6 aprobado (30 módulos). Smoke Vite→FastAPI→MySQL aprobado para lecturas públicas HTTP 200.
- Pendiente: E2E interactivo de navegador, autenticación/flujo Admin, carga de archivos reales, despliegue externo y persistencia/backup de producción. Las categorías de demo no están aprobadas para contenido real.
- Seguridad de dependencias: `npm audit` reportó 2 vulnerabilidades altas (`vite` directa y `source-map-js` transitiva); no se actualizaron paquetes sin autorización.

Los detalles, comandos y límites están en [`VALIDACION_Y_PENDIENTES.md`](VALIDACION_Y_PENDIENTES.md) y en la bitácora de `06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/`.
