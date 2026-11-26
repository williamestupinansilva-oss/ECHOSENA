# Base de datos, migraciones y seeds de demostración

**Versión de referencia:** ZIP adjunto `ECHOSENA-main.zip` (SHA-256 `36587b39ea8e5dedfadc19ffadc6d0fa781aada7fe498146be86929b14386e46`).  
**Última actualización:** 22 de noviembre de 2026.

## Base nueva

`database/schema.sql` crea `echosena_db` con `utf8mb4` y `utf8mb4_unicode_ci`, y define las nueve tablas de la aplicación. Ejecútelo únicamente en una instancia MySQL y un entorno seleccionados para EchoSena:

```bash
mysql -u <usuario> -p < database/schema.sql
```

El esquema no se aplica automáticamente al iniciar FastAPI. No ejecute este archivo sobre una base con tablas o datos que desee conservar: sus `CREATE TABLE` no están planteados como actualización de una instalación existente.

Después de crear el esquema, puede cargar los registros sintéticos de `database/seed.sql`:

```bash
mysql -u <usuario> -p echosena_db < database/seed.sql
```

El seed es opcional y está destinado a desarrollo, pruebas y demostraciones locales. Está diseñado para no duplicar sus propias filas al volver a ejecutarse; eso no significa que deba cargarse sin revisar una base que ya tenga datos.

## Actualizar una base existente

Antes de una actualización, identifique la versión del esquema, compruebe que las precondiciones de cada script se cumplen y genere un respaldo cuya restauración sea viable. Aplique manualmente, en este orden, solo las migraciones pendientes:

1. `database/migrations/20261122_01_noticias_reportes.sql`: agrega `noticias.motivo_rechazo` y corrige el valor predeterminado del estado de `reportes`.
2. `database/migrations/20261122_02_medios_noticia.sql`: crea la tabla `medios_noticia`, su índice por `noticia_id` y la clave foránea hacia `noticias`.

Las migraciones no se ejecutan desde el arranque de la aplicación. La migración 01 requiere que `motivo_rechazo` todavía no exista y no es idempotente; no la ejecute dos veces. La migración 02 declara `CREATE TABLE IF NOT EXISTS`, pero compruebe igualmente que una tabla ya existente tenga la estructura esperada. No se debe inferir que una migración se aplicó porque su archivo esté presente en el repositorio.

La vía inversa no está automatizada. En caso de fallo, detenga la operación y restaure el respaldo probado; no improvise un `DROP` o una reversión destructiva sobre datos compartidos.

## Alcance de los datos ficticios

El seed contiene dos usuarios con rol `Usuario`, dos categorías rotuladas `[DEMO]`, tres noticias `[FICTICIA]` en estados `PUBLICADO`, `PENDIENTE` y `RECHAZADO`, un comentario y un reporte de ejemplo. Los correos usan el dominio reservado `.invalid`. Los campos de contraseña guardan hashes bcrypt de secretos aleatorios que no se conservaron; por tanto, no se distribuyen credenciales de acceso y no se crea un Administrador.

Los nombres de categoría son datos inventados exclusivamente para la demostración, no reglas ni un catálogo aprobado por el equipo o instructor. Reemplácelos por categorías acordadas antes de usar la instancia para contenido real. Los textos publicados también son ficticios y pueden mostrarse en la vista pública si se conecta esta base al frontend.

El seed no agrega filas a `imagenes_noticia` ni `medios_noticia`, ya que el paquete no contiene los archivos binarios correspondientes. No se debe mostrar un registro de metadatos como si el archivo físico existiera.

## Límites

Esta guía no autoriza conexión a producción, modificación de bases compartidas, despliegue externo, carga de contenido real ni aprovisionamiento de una cuenta Administrador. Las pruebas de MySQL deben hacerse con una instancia y bases desechables, separadas de cualquier servicio del equipo.
