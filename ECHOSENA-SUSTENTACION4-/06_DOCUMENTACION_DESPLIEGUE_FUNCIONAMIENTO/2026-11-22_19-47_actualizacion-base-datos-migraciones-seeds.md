# Bitácora — actualización de base de datos, migraciones y seeds ficticios

**Fecha y hora local:** 22 de noviembre de 2026, 19:47 (UTC−05:00; zona `America/Bogota`).  
**Versión de referencia:** ZIP adjunto `ECHOSENA-main.zip`, SHA-256 `36587b39ea8e5dedfadc19ffadc6d0fa781aada7fe498146be86929b14386e46`. La fuente se conservó intacta; los cambios se hicieron sobre una copia de trabajo. No se identificó un commit Git asociado a esta copia.

## Objetivo y autorización

Completar los cambios autorizados sobre esquema y seeds ficticios, comprobar el comportamiento de la base de datos, la cadena de migraciones, backend y frontend en un ambiente interno aislado, documentar resultados y preparar una nueva entrega ZIP solo tras validar su integridad. El usuario autorizó expresamente esos cambios y las pruebas en el sandbox con dependencias instaladas y MySQL temporal; no se autorizó producción, bases compartidas ni despliegue externo.

## Trabajo realizado

En `database/schema.sql` se fijaron `utf8mb4` y `utf8mb4_unicode_ci` y se declaró el índice de medios que ya existe en la migración correspondiente. `database/seed.sql` quedó con dos usuarios ficticios, dos categorías marcadas `[DEMO]`, tres noticias ficticias en estados distintos, un comentario y un reporte. Los correos usan `.invalid`; los hashes bcrypt se generaron desde secretos aleatorios descartados; no se creó un Administrador ni se agregaron referencias a archivos multimedia inexistentes.

Se actualizaron `README.md`, `TODO.md` y `VALIDACION_Y_PENDIENTES.md`, y se añadió `03_DOCUMENTACION_DESARROLLO/database_DOCS/BASE_DE_DATOS_MIGRACIONES_SEEDS.md`. Las migraciones existentes `20261122_01_noticias_reportes.sql` y `20261122_02_medios_noticia.sql` no se editaron: cada archivo fue comparado byte a byte con el incluido en el ZIP fuente y ambos coincidieron. Sus SHA-256 son, respectivamente, `fb8a1a7e445423e8856951e75f551d5f7ddd4b4ccc8b587d0bf44c2e11c74219` y `8c6762bb336fdccbf50ed2740a7ae84cb87d2d9242c39fe9d078df8bac5c53ef`.

## Entorno y datos de prueba

Las comprobaciones se realizaron en el sandbox privado con MySQL 8.0.46 local y bases desechables. Backend y frontend se probaron desde copias temporales con dependencias; no se cambiaron los manifiestos ni los lockfiles del proyecto. Las lecturas de integración usaron un usuario MySQL local de solo lectura. Todos los registros fueron sintéticos; no se conectó una base del equipo ni producción.

## Verificaciones y resultados

1. **Esquema nuevo:** se aplicó `database/schema.sql` a una base MySQL recién creada. Se observaron nueve tablas, charset/collation `utf8mb4`/`utf8mb4_unicode_ci`, índice de medios y clave foránea de `medios_noticia`. Resultado: aprobado.
2. **Seed e idempotencia:** la carga creó dos usuarios, dos categorías `[DEMO]`, tres noticias `[FICTICIA]` (`PUBLICADO`, `PENDIENTE`, `RECHAZADO`), un comentario y un reporte. Al repetirla, los conteos no cambiaron. En el primer intento se omitió el nombre de la base y MySQL devolvió `ERROR 1046 (3D000): No database selected`; esa llamada no insertó filas. Se repitió seleccionando explícitamente `echosena_db` y la prueba pasó. Resultado final: aprobado.
3. **Migraciones sobre estado previo simulado:** se preparó una fixture desechable con una fila sintética de usuario, categoría, noticia y reporte. Para representar el esquema anterior, solo en esa fixture se retiró el campo y tabla que las migraciones añadirían y se restauró el default previo. Se aplicaron ambas migraciones originales en orden. Se constató que las cuatro filas permanecieron, se añadió `motivo_rechazo`, el default quedó `Pendiente` y se crearon la tabla, el índice y la FK de medios. Resultado: aprobado para esta fixture; no prueba una base real preexistente.
4. **Backend:** la suite `pytest` terminó con 17 pruebas aprobadas y una advertencia de deprecación de Starlette/httpx. `python -m compileall -q app tests` terminó correctamente. Resultado: aprobado para las pruebas ejecutadas.
5. **Frontend:** `npm run build` completó con Vite 7.3.6 y 30 módulos transformados. Resultado: aprobado para compilación/build.
6. **Conexión integrada Vite → FastAPI → MySQL:** FastAPI y Vite se iniciaron en loopback (`127.0.0.1`); la página frontend y `/docs` respondieron HTTP 200. Las solicitudes de categorías y noticias a través del proxy de Vite respondieron HTTP 200; se recibieron dos categorías demo y una sola noticia pública. `PENDIENTE` y `RECHAZADO` no se expusieron al visitante anónimo. Los registros de Uvicorn muestran HTTP 200 en `/docs`, `/api/categorias/` y `/api/noticias/`. Resultado: aprobado para este smoke test HTTP, no para E2E interactivo.
7. **Auditoría de dependencias:** `npm audit` reportó dos vulnerabilidades altas: `vite` (directa) y `source-map-js` (transitiva). No se ejecutó `npm audit fix` ni se actualizaron dependencias porque no estaban dentro del alcance autorizado.
8. **Limpieza del entorno:** se eliminaron las bases desechables `echosena_db` y `echosena_migration_fixture_20261122` y el usuario temporal `echosena_internal_api_test`; MySQL quedó detenido. La comprobación final observó servicio inactivo, ningún listener en los puertos 3306, 8000 o 5173 y ningún proceso activo de MySQL, FastAPI o Vite.

## Alcance por capa, límites y riesgos

- **Base de datos/migraciones:** esquema y seed probados en MySQL; migraciones ejecutadas solo en fixture sintética. No se alteró una base real del equipo.
- **Backend/conexión:** pruebas existentes, compilación y lecturas de API integradas con MySQL verificadas; no se ejercieron todos los flujos autenticados ni CRUD.
- **Frontend:** build y respuesta HTTP local verificados; no se hizo una prueba manual interactiva en navegador.
- **Archivos multimedia:** no se cargaron archivos reales y no se verificó reproducción/almacenamiento persistente; el seed no genera metadatos sin binarios.
- **Despliegue:** no realizado ni verificado externamente. Tampoco se comprobaron backup/restore ni persistencia tras reinicio.
- **Contenido demo:** las categorías `[DEMO]` son ejemplos no aprobados como catálogo del producto; deben reemplazarse por valores acordados antes de uso real. El seed no ofrece credenciales funcionales.
- **Seguridad de dependencias:** las dos vulnerabilidades altas de npm quedan pendientes de evaluación y autorización para actualizar paquetes.

## Estado y siguiente paso

Los cambios de base de datos y la documentación están implementados; las comprobaciones enumeradas pasaron en el alcance descrito, con la advertencia de pruebas y el hallazgo npm señalados. Un ZIP preliminar de 135 archivos pasó `unzip -t`, extracción limpia y comparación SHA-256 de 135/135 archivos contra la copia de trabajo; también se confirmó raíz única y exclusión de dependencias, builds, cachés, bytecode, `.env` y medios de runtime, manteniendo ambos `.env.example`. Ese candidato se descartó. Después de cerrar esta bitácora y el informe se generó el ZIP final y se repitieron los controles sobre él: `unzip -t` sin errores, una sola raíz `ECHOSENA-main` y hashes coincidentes de 135/135 archivos tras extracción limpia. El sidecar `.sha256` de la entrega contiene el checksum; no se incluye un hash autocontenido en este documento.

**Costo:** no se hicieron compras ni se usaron servicios externos de pago; el costo interno del sandbox no está verificado.
