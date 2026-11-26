# Plan de implementación — medios en noticias EchoSena

## Objetivo y alcance

Partiendo de v4, agregar una carga real y autorizada de imágenes y video como adjuntos de noticias; habilitar la interfaz mínima de Usuario y Administrador necesaria para proponer, revisar y publicar esas noticias; documentar flujos y costo incremental. Mantener v3 y v4 intactas. No publicar ni cambiar el alojamiento del proyecto.

## Decisiones de producto

- Una noticia se crea primero en `PENDIENTE`. Después se adjuntan archivos; la UI informa cuál archivo falló y conserva el ID de noticia para reintentar.
- Imágenes permitidas: JPEG/JPG, PNG, WebP; hasta cinco por noticia; máximo 5 MiB cada una.
- Video permitido: MP4 o WebM; uno por noticia; máximo 50 MiB.
- Categoría obligatoria seleccionada del catálogo existente; si se adjuntan imágenes, la primera queda como portada por defecto y el autor puede elegir otra. Cada noticia tiene como máximo una portada, siempre una imagen (nunca un video); sin imágenes se muestra un estado visual vacío.
- Una persona sin sesión solo accede a medios de noticias `PUBLICADO`. El autor puede consultar medios de sus propias noticias privadas (incluida una rechazada), pero solo cargar adjuntos y cambiar portada de su propia noticia pendiente desde la UI; el endpoint DELETE permite borrado autorizado, aunque la interfaz no lo expone después del envío. Administrador puede revisar y moderar. La decisión se aplica también en backend.
- Al rechazar una noticia, el Administrador debe ingresar motivo como exige el API vigente.
- Crear un rol Usuario mediante registro público; Administrador solo se aprovisiona por mecanismo controlado preexistente, nunca mediante formulario de registro público.
- Almacenamiento físico local de la aplicación para demo y tests; metadatos en una tabla nueva `medios_noticia`. Los archivos subidos no se incluyen en el ZIP ni se versionan.
- Mantener intacta la tabla y API heredadas `imagenes_noticia`; la carga nueva utiliza el módulo multimedia v5.
- Sin transcodificación, thumbnails automáticos, streaming adaptativo, carga reanudable ni antivirus en este alcance. Los navegadores reproducen solo formatos soportados.

## Contrato API

Todos los siguientes endpoints usan el prefijo `/api`.

- `POST /medios-noticia`: `multipart/form-data` con `noticia_id`, `archivo` y `es_portada` opcional; requiere Bearer JWT. El servidor coteja extensión, MIME declarado y firma binaria inicial, asigna un nombre seguro y ubicación; la respuesta incluye `es_portada` y URL del endpoint de archivo.
- `GET /medios-noticia/noticia/{noticia_id}`: devuelve metadata legible para el visitante si la noticia está publicada; para pendientes exige ser autor o Administrador.
- `GET /medios-noticia/{medio_id}/archivo`: entrega inline el archivo; verifica estado/propiedad/rol antes de leerlo.
- `PATCH /medios-noticia/{medio_id}/portada`: establece una imagen adjunta como portada, quitando la portada previa de forma transaccional y con autorización.
- `DELETE /medios-noticia/{medio_id}`: autor solo para su noticia pendiente; Administrador según permiso; borra metadata y el archivo administrado.
- Persistir `noticia_id`, tipo (imagen/video), `es_portada`, nombre original saneado, nombre único del servidor, MIME validado, bytes y fecha.

Validar con límites de bytes, extensión, MIME declarado permitido y firma binaria inicial (no equivale a decodificar o analizar completamente el archivo); no construir rutas a partir de entrada no confiable. Guardar fuera de una carpeta pública estática y no exponer adjuntos pendientes mediante URL estática sin autorización.

## Integración frontend

- Mantener `frontend/src/App.jsx`, `frontend/src/services/api.js` y `frontend/src/styles.css` como puntos de entrada del cliente React existente.
- Añadir registro/login con token de sesión, logout y diferencia de navegación según rol.
- Usuario: lista/busca/filtra noticias públicas; propone título/categoría obligatoria/contenido; previsualiza/elige medios válidos y selecciona portada; consulta estado y adjuntos propios.
- Administrador: cola de pendientes, detalle con portada y adjuntos, publicar/rechazar con motivo.
- Obtener medios privados por `fetch` autenticado y reproducir imágenes/video mediante URL blob temporal; revocar URLs al cambiar/cerrar detalle.
- Mostrar progreso/resultado de cada carga; evitar declarar completada la noticia si un medio falla.

## Estructura a modificar

- `backend/app/models/`: modelo `MedioNoticia`; relación con Noticia.
- `backend/app/schemas/`, `controllers/`, `routes/`: contrato, persistencia y validación de adjuntos.
- `backend/app/main.py`: registrar router nuevo.
- `database/schema.sql` y `database/migrations/`: tabla para instalaciones nuevas y migración no destructiva para bases existentes.
- `backend/tests/`: autorización, tamaño/formato, carga, lectura por rol, borrado y rollback de archivos.
- `frontend/src/`: registro/sesión, formulario de noticia, cola administrativa, previsualización.
- `.gitignore`: excluir uploads de ejecución, no código/migraciones.
- `05_PLAN_CIERRE_T4/`: descripción final de interfaces/costo y copia del mockup conceptual.

## Diseño

Reutilizar la identidad ya existente de EchoSena: estética editorial de autoridad periodística y sello de verificación, superficies papel/blanco, tinta azul muy oscura y acento verde verificado. Conservar contraste accesible y componentes actuales; los adjuntos se integran como parte de las noticias, no como un módulo visual desconectado. El mockup incluido es conceptual y no reemplaza el comportamiento implementado.

## Costo y límites de despliegue

El costo incremental de caja para escribir el código y demostrarlo en almacenamiento local es COP 0; no se contratará un proveedor de multimedia ni una conversión de video. El tope previo del proyecto sigue siendo COP 100.000 para las dos sesiones de asesoría acordadas como propuesta. El almacenamiento persistente/hosting de producción no está cotizado ni configurado; antes de usar el sistema con público se debe seleccionar proveedor, confirmar precio, backups y retención. Un filesystem efímero puede perder archivos al reiniciar.
