# EchoSena — informe de validación y cambios v3–v6

**Fecha:** 22 de noviembre de 2026  
**Proyecto base:** `ECHOSENA-main-corregido-v2.zip`  
**SHA-256 de la base:** `4be961690d5ec4c634af5e58e64415cf45d4f4b04ae6dc2d16c2ddeb12dc70de`  
**Fuente documental recibida:** `ECHOSENA-PDF.zip`, SHA-256 `b48e57ba69982f111467a3b9cdd5578ce7bab7041ce1044985c7cfe4bfaa6bcc`

## Resultado de la actualización

Se generó una nueva versión del proyecto con las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` organizadas para contener solo archivos PDF. Se mantuvieron intactos los 11 PDFs recibidos y se añadieron 11 conversiones (7 de DOCX/XLSX y 4 de imágenes). Los 11 originales editables/imagen se preservaron byte por byte bajo `FUENTES_ORIGINALES/`, fuera de 01/02. Las conversiones derivadas se marcan en su nombre y se separan de los PDFs recibidos para no confundir una exportación con una especificación vigente.

## Método y calidad comprobada

- DOCX/XLSX: LibreOffice en modo headless a PDF. Los PDFs de Word conservan texto seleccionable. Los cuatro XLSX se procesaron en copias temporales con áreas de impresión reales; se usó orientación apaisada A3, escala a una página de ancho, paginación vertical natural y encabezado repetido. Los archivos editables originales no se alteraron.
- Imágenes: se incrustaron sin recorte, cambio de proporción ni ampliación artificial. `pdfimages -list` confirmó los píxeles originales: captura 785×452 a 120 ppi; casos de uso 2403×1368 a 200 ppi; MER 2433×1292 a 200 ppi; MR 1973×1165 a 200 ppi.
- Texto de las siete fuentes Office: la verificación automatizada encontró **100% de cobertura de tokens textuales relevantes** entre fuente y PDF convertido. Se inspeccionaron visualmente muestras del inventario, reglas, diccionario, requisito y taller, además de las cuatro imágenes convertidas.
- Las exportaciones tienen texto e imágenes legibles al ampliar; todos los PDFs son no vacíos y cuentan con páginas válidas. La captura de WhatsApp tiene resolución intrínseca de 785×452: el PDF mantiene esa calidad fuente, no inventa detalle adicional.

Las conversiones pueden paginar distinto de los PDFs recibidos (por ejemplo, requisito convertido del DOCX: 6 páginas frente a 4 del PDF recibido; taller convertido: 16 frente a 8). Por eso ambas versiones se conservaron: el PDF recibido se mantiene como referencia del paquete documental actual; el archivo con sufijo `_DESDE_..._ORIGINAL` es solo la conversión directa del editable/fuente.

## Estado del código y pruebas

No se modificaron código, esquema ni migración para esta entrega. Se compararon 84 archivos heredados ajenos a documentos y material fuente con v2: son idénticos byte por byte; además, los 11 PDFs recibidos y los 11 originales editables se contrastaron por bytes y permanecen idénticos.

| Verificación en staging v3 | Resultado | Alcance/límite |
|---|---|---|
| Pytest backend | **11 aprobadas** | SQLite y pruebas de API/configuración; una advertencia no bloqueante por deprecación Starlette/httpx. |
| `python -m compileall -q app tests` | Aprobado | Sintaxis/compilación Python. |
| `npm run build` | Aprobado | Vite 7.3.6; dependencias reutilizadas de la verificación anterior y artefactos temporales eliminados al terminar. |
| PDFs bajo `01/02` | **22/22 válidos**, cero archivos no PDF | `pdfinfo`/`pdftotext` exitosos y al menos una página por archivo. |

MySQL real, aplicación de migración, persistencia real, carga/servicio binario de imágenes y cobertura CRUD completa siguen sin verificarse.

La clasificación de documentos y las decisiones de dominio abiertas se mantienen en `DOCUMENTOS_Y_VIGENCIA.md`. Los asuntos pendientes no cambian por convertir archivos: rol Verificador, estado `REPORTADO`, cascadas, verificaciones múltiples, anonimato de reportes y normalización de estados siguen requiriendo decisión.

## Integridad del ZIP v3

El ZIP corregido v3 se generó con 120 archivos. `unzip -t` terminó sin errores; se extrajo en un directorio limpio y los SHA-256 de los **120/120** archivos coinciden con el staging. En la extracción, `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` contienen en conjunto exactamente 22 PDFs y ningún archivo no PDF. El paquete no incluye `.env`, `.venv`, `node_modules`, `dist`, cachés ni bytecode. El ZIP fuente y las versiones corregidas anteriores v1/v2 no se sobrescribieron. El checksum definitivo del ZIP se entrega en su sidecar `.sha256`.

## Alcance documental v4 — plan de cierre T4

La v4 se deriva del ZIP v3 verificado, SHA-256 `94265291a537ce82ed83e4a33d524b36953e772b123f47901f26dea80cba331c`. Añade `05_PLAN_CIERRE_T4/` con calendario hasta el 26 de noviembre, presupuesto propuesto de COP 100.000, matriz criterio por criterio para los 12 renglones y registro separado de decisiones/reglas que se proponen diferir. El README enlaza los documentos.

La v4 es una actualización documental: no modifica código, esquema ni migraciones, y no ejecuta ahora las actividades futuras del plan. Los estados de la matriz son la línea base examinada de v3; la existencia del plan no acredita despliegue, operación MySQL, pruebas nuevas, backup/restore, manuales con capturas reales, retrospectiva ni sustentación. Los resultados de 11 tests SQLite, `compileall` y build Vite son los de la validación v3 y no se presentan como evidencia de cierre de checklist. El presupuesto es una propuesta condicionada a tarifa fija total; no se contrató ni pagó asesoría. No garantiza aprobación del jurado.

El registro de alcance futuro solo incluye decisiones de dominio ambiguas o ampliaciones fuera de la rúbrica. Ninguno de los 12 criterios se elimina como opcional; si alguno no se demuestra en la fecha límite, debe figurar pendiente, con causa y evidencia disponible.

## Empaquetado e integridad de la v4

El ZIP v4 contiene 123 archivos: 120 heredados de v3, de los cuales 118 permanecen idénticos; solo se editaron `README.md` y este informe para documentar la adición; se añadieron los tres documentos de `05_PLAN_CIERRE_T4/`. `unzip -t` terminó sin errores; el ZIP se extrajo en un directorio limpio y los SHA-256 de los **123/123** archivos coinciden con el staging v4. Los nombres UTF-8 acentuados se preservan. `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` conservan 22 PDFs y cero archivos no PDF. Se excluyeron `.env`, `.venv`, `node_modules`, `dist`, cachés y bytecode. El checksum final se entrega en el sidecar `.sha256` junto al ZIP.

Las pruebas de aplicación no se repitieron para v4 porque no cambió código ni esquema. Los resultados funcionales reportados siguen siendo los de v3 y tienen los límites descritos arriba; la comprobación nueva para v4 cubre documentos, estructura, nombres y empaquetado, no ejecución MySQL, despliegue ni cumplimiento futuro de la checklist.


## Implementación multimedia v5 — validación local del 22 de noviembre de 2026

La versión v5 se deriva del ZIP v4 indicado en `05_PLAN_CIERRE_T4/PLAN_DE_CIERRE_26_NOV_COP100000.md`. v3 y v4 se mantuvieron intactas. Se añadió la API `medios_noticia`, su modelo/relación, schema y migración `database/migrations/20261122_02_medios_noticia.sql`; la UI React ahora incluye registro/login, vistas mínimas por rol, creación de noticia con categoría obligatoria, previsualización/carga de medios, selección de portada, consulta de adjuntos y moderación editorial. Se conservaron el router y la tabla heredados `imagenes_noticia`.

| Verificación v5 | Resultado | Alcance/límite |
|---|---|---|
| `python -m pytest -q` | **17 aprobadas** | SQLite desechable; incluye seis pruebas nuevas para carga, lectura, permisos, firma/tipo/tamaño/cupos, portada, borrado/protección de ruta y categoría existente. Archivos de bytes sintéticos/de prueba, no corpus real decodificable. |
| Advertencia de prueba | 1 advertencia | Starlette avisa de la deprecación de usar `httpx` con `starlette.testclient`; no bloqueó la suite. |
| `python -m compileall -q app tests` | Aprobado | Sintaxis de backend. |
| `npm run build` | Aprobado | Vite 7.3.6; 30 módulos transformados. |
| Migración `20261122_02_medios_noticia.sql` | Inspección estática aprobada | Crea tabla aditiva con FK; no contiene `DROP`, `TRUNCATE` o `DELETE`; no fue ejecutada en MySQL. |
| Límites/portada/categoría | Verificados en código y pruebas parciales | Firma binaria inicial y MIME/extension allowlist, no decodificación integral del formato; categoría existente se revisa en backend; cover por defecto, cambio único y fallback al borrar. |
| Smoke de integración frontend→API→MySQL | Aprobado en sandbox local | MySQL 8.0.46; `schema.sql` aplicado en base vacía; API y Vite respondieron 200; consultas de categorías/noticias vía proxy devolvieron `[]`. No es prueba E2E de navegador ni de flujo autenticado. |

**Aún no comprobado en v5:** aplicación de migración sobre una base existente; flujo E2E interactivo en navegador y con usuario/Administrador; archivos reales completos y reproducción de video; despliegue externo; retención tras reinicio; backup/restore de medios; ni costo de almacenamiento duradero. El MySQL fue una instancia local aislada del sandbox, no la base del equipo ni producción. El almacenamiento local puede ser efímero en hosting.

Los endpoints de medios están protegidos por autorización backend. Los adjuntos de noticias no públicas quedan disponibles para el autor y Administrador; el público obtiene únicamente medios de noticias `PUBLICADO`. El directorio predeterminado es `backend/media/noticias`, configurable con `ECHOSENA_MEDIA_DIR`; `.gitignore` excluye los uploads runtime. Las reglas/tamaños actuales son decisiones técnicas provisionales y deben confirmarse antes de producción.

La implementación no cambia la matriz de aprobación del jurado: v5 aporta evidencia parcial para D2 y documentación de la funcionalidad, pero no demuestra por sí sola los 12 criterios. La actualización por criterio está en `05_PLAN_CIERRE_T4/MATRIZ_CHECKLIST_12_CRITERIOS.md`. Las comprobaciones de extracción limpia, igualdad de archivos heredados y SHA-256 del ZIP v5 se registran en la sección siguiente.


### Empaquetado final v5 — comprobación posterior

Se generó `ECHOSENA-main-v5-multimedia.zip` como archivo nuevo, sin sobrescribir el ZIP base v4. El ZIP contiene **132 archivos**: los 123 archivos heredados de v4 están presentes (16 actualizados y 9 añadidos), sin archivos heredados faltantes. `unzip -t` aprobó; tras extraer en una carpeta limpia, los SHA-256 de los **132/132** archivos coincidieron con el staging. Las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` conservan 22 PDFs y cero archivos no PDF. No se incluyeron `.env`, dependencias, builds, cachés, bytecode ni medios runtime; se conservaron `.env.example` de backend y frontend. El checksum exacto del ZIP final está en el sidecar `.sha256` entregado junto al archivo. El checksum de la base v4 se revalidó y permanece `048525bed090218edb292193640b40b447f16da1fcde4eeabfb7e11e4f2b0f2e`.


## Smoke test integrado local — 22 de noviembre de 2026

Para comprobar la cadena local se instaló MySQL 8.0.46 en el sandbox aislado, se creó `echosena_db` y se aplicó `database/schema.sql` a la base nueva. Se verificaron nueve tablas y una conexión desde SQLAlchemy/PyMySQL. Se iniciaron FastAPI en `127.0.0.1:8000` y Vite en `127.0.0.1:5173`; la página frontend respondió HTTP 200, `/` de FastAPI y `/docs` respondieron HTTP 200, y las consultas `GET /api/categorias/` y `GET /api/noticias/` hechas a través del proxy de Vite también respondieron HTTP 200 con `[]`. Esto confirma el flujo de lecturas frontend/proxy→API→MySQL para una base recién instalada y vacía.

Esta verificación no es E2E interactiva de navegador: no se registró ni autenticó un usuario, no se creó/publicó una noticia, no se cargaron archivos y no se aplicó una migración sobre datos preexistentes. La base y credenciales son solo del sandbox; no se incluyeron en el ZIP ni son las credenciales de la base del equipo. El catálogo vacío explica que la UI no permita proponer noticias hasta insertar categorías aprobadas. El sandbox local no equivale a despliegue ni almacenamiento persistente de producción.


## Actualización de base de datos, migraciones y seeds ficticios — 22 de noviembre de 2026

**Fuente de esta actualización:** `/home/ubuntu/upload/ECHOSENA-main.zip`, SHA-256 `36587b39ea8e5dedfadc19ffadc6d0fa781aada7fe498146be86929b14386e46`. Trabajo ejecutado en una copia aislada; no se modificó la fuente adjunta.

| Comprobación | Resultado real | Alcance |
|---|---|---|
| MySQL / esquema nuevo | **Aprobado** en MySQL 8.0.46. `schema.sql` creó 9 tablas; la base quedó con `utf8mb4` y `utf8mb4_unicode_ci`; se verificaron el índice nombrado y la FK de `medios_noticia`. | Base recién creada y desechable dentro del sandbox. |
| Seed ficticio | **Aprobado**. Dos usuarios, dos categorías `[DEMO]`, tres noticias `[FICTICIA]`, un comentario y un reporte. La segunda ejecución mantuvo exactamente los conteos; no se agregaron metadatos multimedia sin archivos físicos. | Solo datos sintéticos; correos `.invalid`; hashes bcrypt de secretos aleatorios descartados; sin credenciales ni Administrador. Categorías no aprobadas para producción. |
| Migraciones 01 y 02 | **Aprobadas en MySQL real**, aplicadas en orden a una fixture sintética con una fila preexistente por usuario, categoría, noticia y reporte. Después se comprobaron datos conservados, columna `motivo_rechazo`, default `Pendiente`, tabla `medios_noticia`, índice y FK. | Para simular la versión previa, en esa base desechable se quitaron el campo y la tabla objetivo y se fijó un default previo distinto. No era una copia de una base del equipo; los archivos de migración del proyecto quedaron intactos. |
| Conexión SQLAlchemy/PyMySQL y API | **Aprobado** para lecturas con usuario MySQL local de solo lectura. | Conexión TCP a `127.0.0.1:3306`; no se guardaron credenciales en el proyecto. |
| Vite → FastAPI → MySQL | **Aprobado** para la ruta de lectura pública: frontend `/` HTTP 200, FastAPI `/docs` HTTP 200, categorías vía proxy HTTP 200 con dos registros y noticias vía proxy HTTP 200 con una noticia `PUBLICADO`. `PENDIENTE` y `RECHAZADO` no aparecieron para el visitante anónimo. | Smoke test HTTP de integración; no equivale a un recorrido E2E interactivo en navegador. |
| Pytest | **17 aprobadas, 1 advertencia** deprecada de Starlette/httpx. | Pruebas existentes de backend, ejecutadas desde una copia temporal con SQLite donde correspondía. |
| `python -m compileall -q app tests` | **Aprobado**. | Sintaxis/compilación backend. |
| `npm run build` | **Aprobado** con Vite 7.3.6; 30 módulos transformados. | Build ejecutado en una copia temporal con las dependencias fijadas por el lockfile. |
| `npm audit` | **2 vulnerabilidades altas**: `vite` (directa) y `source-map-js` (transitiva); hay solución disponible según el audit. | No se ejecutó `npm audit fix` ni se modificaron dependencias, fuera del alcance autorizado. Requiere decisión/actualización posterior. |

Durante la primera ejecución del seed se omitió el nombre de la base en el comando y MySQL respondió `ERROR 1046 (3D000): No database selected`; esa invocación no insertó datos. Se repitió indicando `echosena_db` y las cargas posteriores aprobaron, incluida la comprobación de idempotencia.

No se alteraron bases compartidas ni producción, no se desplegó externamente, no se usó navegador para una prueba interactiva, no se autenticaron usuarios, no se cargaron archivos reales y no se verificó persistencia durable/backup/restore. La lista de categorías es demostrativa y debe reemplazarse por valores aprobados antes de uso real. La alerta de npm permanece pendiente de autorización para actualizar dependencias.


## Control de empaquetado preliminar — 22 de noviembre de 2026

El primer ZIP candidato de esta actualización incluyó 135 archivos bajo una única raíz `ECHOSENA-main`. `unzip -t` terminó sin errores; se extrajo a un directorio limpio y los SHA-256 de los **135/135** archivos coincidieron con la copia de trabajo usada para generar ese candidato. Se confirmó la presencia de esquema, seed, guía y bitácora; se excluyeron `.env`, dependencias (`node_modules`/entornos virtuales), `dist`, cachés, bytecode y medios de runtime; se conservaron los `.env.example` seguros. Ese candidato se descartó como preliminar.

El ZIP final se generó después de cerrar esta documentación y pasó de nuevo los controles: 135 archivos, una raíz `ECHOSENA-main`, `unzip -t` sin errores y extracción limpia con coincidencia SHA-256 de **135/135** archivos respecto de la copia de trabajo empaquetada. No contiene `.env`, dependencias, builds, cachés, bytecode ni medios runtime. Su checksum se proporciona en el sidecar `.sha256` junto al archivo de entrega.

## Cierre de validación interna — 25 de noviembre de 2026

Esta sección es la referencia vigente para la entrega interna y no reemplaza las bitácoras históricas anteriores. La versión actual incorpora autenticación, seed demo, CRUD administrativos, manejo genérico de errores, cola editorial y un Centro de gestión reorganizado por módulos: Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias.

| Verificación final | Resultado |
|---|---|
| Suite backend | **28 pruebas aprobadas** |
| `compileall` | Aprobado |
| `npm run build` | Aprobado con Vite 7.3.6 |
| Smoke E2E HTTP | **Aprobado**: health, login y CRUD administrativo |
| Recorrido funcional de navegador | **Aprobado** con Usuario y Administrador |
| Panel administrativo | **Aprobado**: navegación por módulos y acciones CRUD |

Se validaron registro, login, creación de noticia pendiente, revisión editorial, publicación, aparición en catálogo público, creación/eliminación de categoría, actualización de reporte, creación de verificación y creación de evidencia. El Docker Engine/MySQL del equipo de entrega y el almacenamiento durable de producción siguen siendo validaciones de infraestructura, no fallos de la versión interna.

