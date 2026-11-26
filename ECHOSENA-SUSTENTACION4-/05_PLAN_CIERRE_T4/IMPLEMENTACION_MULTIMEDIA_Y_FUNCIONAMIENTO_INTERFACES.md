# Carga de imágenes y videos — funcionamiento por interfaz y costo

**Proyecto:** EchoSena · v5 derivada de v4
**Solicitud:** permitir adjuntar imágenes y videos a noticias y documentar las vistas de Usuario y Administrador.  
**Estado:** código multimedia y vistas por rol implementados. La evidencia que sigue corresponde a pruebas automatizadas y build local; no demuestra E2E de navegador, MySQL, despliegue ni almacenamiento de producción.

## 1. Qué se implementará

La noticia tiene título, categoría obligatoria seleccionada del catálogo existente y contenido textual. Al enviar el formulario, el backend crea primero la noticia con estado `PENDIENTE`; después la interfaz carga los archivos adjuntos a esa noticia de forma secuencial. Si se adjuntan imágenes, la primera se marca como portada por defecto y el Usuario puede escoger otra. Cada noticia admite como máximo una portada y debe ser imagen, nunca video; una noticia de solo texto conserva una tarjeta sin imagen. Si falla una carga, la interfaz conserva el ID/estado, identifica adjuntos y permite reintentar sin volver a crear la noticia.

Se usa almacenamiento de archivos del servidor para desarrollo/demo y una tabla relacional de metadatos. Por defecto, los archivos se guardan bajo `backend/media/noticias`; `ECHOSENA_MEDIA_DIR` permite cambiar el directorio. Cada archivo tiene un nombre aleatorio generado por el servidor. El backend coteja extensión y MIME declarado con la lista permitida y valida una firma binaria inicial; esto no equivale a decodificar el medio completo ni a analizarlo con antivirus. El acceso pasa por el API, que comprueba estado de publicación y autorización.

### Límites del primer alcance

- Imágenes: JPEG/JPG, PNG y WebP; máximo **5 imágenes por noticia**, **5 MiB por archivo**.
- Video: MP4 y WebM; máximo **1 video por noticia**, **50 MiB**.
- Total máximo de referencia: 75 MiB por noticia si se usan los máximos.
- Portada: una imagen seleccionada entre las imágenes adjuntas; nunca se permite elegir un video como portada.
- Rechazar otros formatos, tamaño excesivo, desacuerdo entre extensión/MIME permitido y archivos cuya firma binaria inicial no corresponda al tipo declarado.
- No se implementan transcodificación, conversión, miniaturas de video, subtítulos, edición, streaming adaptativo, antivirus ni moderación automática. El navegador reproduce formatos compatibles.
- La carga de video usa multipart y límite fijo; cargas reanudables/fragmentadas no están incluidas.

## 2. Qué hace cada interfaz

### Vista pública / Usuario

1. **Consulta:** cualquier visitante ve solo noticias `PUBLICADO`, filtra por categoría, busca por texto y abre detalle.
2. **Cuenta:** se puede registrar como Usuario e iniciar/cerrar sesión. El registro público no puede elegir rol Administrador.
3. **Propuesta:** el Usuario con sesión completa título, selecciona una categoría existente y escribe el contenido; elige hasta cinco imágenes y/o un video dentro de los límites anteriores; ve nombre/tamaño, puede quitar una selección y escoge qué imagen será portada (la primera es la predeterminada). Si el catálogo está vacío, el formulario queda deshabilitado; la instalación nueva requiere que el equipo/instructor apruebe y cargue categorías primero (`database/seed.sql` se entrega vacío).
4. **Envío:** la API guarda primero la noticia en `PENDIENTE` con el ID real del Usuario. Después carga cada archivo y la UI muestra estado individual (en espera, subiendo, cargado o error). Si falla un archivo, la noticia no se declara publicada: el Usuario ve el pendiente y puede reintentar adjuntos fallidos.
5. **Mis aportes:** el autor ve sus noticias pendientes, publicadas o rechazadas; consulta los medios propios, incluido el motivo de rechazo. Puede cargar adjuntos y cambiar portada solo mientras la noticia está pendiente. Puede quitar archivos antes de enviar; la interfaz no ofrece edición posterior de texto/categoría ni eliminación de un adjunto ya subido, aunque el endpoint DELETE del backend está autorizado para el autor de una noticia pendiente.
6. **Contenido publicado:** el visitante puede ver las imágenes y reproducir los videos del detalle de una noticia pública. Los adjuntos de noticias pendientes no se exponen a visitantes.

### Vista de Administrador

1. **Inicio de sesión:** usa una cuenta Administrador provisionada por un método controlado; no existe alta pública como Administrador. El procedimiento real para crear/provisionar la primera cuenta Admin sigue pendiente de definir y demostrar.
2. **Cola de revisión:** ve todas las noticias pendientes con título, categoría, autor y fecha.
3. **Detalle y medios:** abre texto, portada, imágenes y video pendientes mediante el API autenticado; las URL de un pendiente no se muestran a visitantes.
4. **Portada:** puede elegir otra imagen adjunta como portada; el backend quita la marca de la anterior. Si se borra una portada y hay otra imagen, se promociona la primera restante.
5. **Decisión:** puede publicar o rechazar. El rechazo debe tener motivo. La operación se verifica en backend, aunque alguien altere la interfaz.
6. **Después de publicar:** la noticia, su portada y sus medios se vuelven accesibles al público. La interfaz no ofrece CRUD completo de adjuntos/categorías para Administración, aunque el backend sí protege los endpoints que existen.

### Maqueta conceptual

La imagen incluida es una idea de distribución, no una captura real ni prueba de funcionalidad. El estado final del código debe prevalecer sobre cualquier control que aparezca en el mockup.

![Maqueta conceptual de las vistas por rol](MOCKUP_VISTA_USUARIO_ADMINISTRADOR.png)

## 3. Diseño técnico y seguridad

- API implementada: `POST /api/medios-noticia` (`multipart/form-data`: `noticia_id`, `archivo`, `es_portada`), `GET /api/medios-noticia/noticia/{id}`, `GET /api/medios-noticia/{id}/archivo`, `PATCH /api/medios-noticia/{id}/portada` y `DELETE /api/medios-noticia/{id}`.
- La ruta de creación exige Bearer JWT; el Usuario solo adjunta a su propia noticia pendiente; el Administrador puede revisar/gestionar conforme a los permisos. El acceso de lectura a noticias no publicadas se limita al autor y al Administrador; lo público solo es accesible cuando la noticia está `PUBLICADO`.
- Validar extensión y MIME declarado permitido, firma binaria inicial, límites de bytes, cantidad por tipo, existencia de la noticia, propiedad y estado. Generar UUID/nombre seguro en servidor para evitar traversal y colisiones. La portada se establece por imagen, el cambio la vuelve única dentro de la transacción, y no se permite video como portada.
- La API devuelve errores manejables; si falla la escritura en BD tras guardar el archivo, elimina el archivo temporal. Al borrar un medio autorizado, elimina metadata y archivo de forma segura; si era portada, promueve otra imagen existente. El control de tamaño ocurre durante la copia desde el archivo temporal de multipart, pero el servidor de aplicación/proxy aún debe imponer límites de cuerpo para evitar consumo excesivo de disco temporal.
- Se preserva la tabla/endpoints heredados `imagenes_noticia` por compatibilidad; la nueva carga real usa la tabla/contrato multimedia documentados en v5.
- La migración crea la nueva tabla de metadatos sin borrar medios previos. Aplicarla a datos reales solo con respaldo y revisión. El script `database/schema.sql` incluirá la tabla para instalaciones nuevas.

### Pendientes de endurecimiento antes de producción

- La validación de medios coteja extensión, MIME declarado y firma inicial; no decodifica completamente imágenes/videos ni ejecuta antivirus. Añadir un parser/escáner aprobado si el riesgo del entorno lo exige.
- FastAPI recibe/formatea el multipart antes de validar el tamaño copiado por bloques; limite también el cuerpo de solicitud en el proxy/servidor y vigile disco temporal. La UI obtiene archivos como `Blob`, por lo que puede cargar el video completo a memoria en vez de transmitirlo por streaming.
- El token JWT de la interfaz se conserva en `sessionStorage` y es accesible a JavaScript; para producción deben evaluarse mitigaciones XSS/CSP y un esquema de sesión seguro, por ejemplo cookie `HttpOnly` con configuración correcta.
- CORS está limitado al origen local en la configuración actual. Un despliegue separado frontend/API requiere una política de orígenes explícita; no abrir CORS globalmente.
- Aprovisionar una cuenta Administrador por un procedimiento controlado y almacenar archivos en volumen persistente con permisos, cuota, respaldo y restauración probados.

## 4. Costo y condiciones

**Costo incremental de caja para el código y la demo local: COP 0.** Se modifica el proyecto existente y se usa almacenamiento local; no se contrató API de imágenes, transcodificación, CDN ni servicio externo. El trabajo de desarrollo del grupo/esta asistencia no equivale a una cotización comercial por horas.

El presupuesto de proyecto previamente fijado en **COP 100.000** permanece como tope/propuesta para dos sesiones de asesoría, sujeto a confirmación escrita de tarifa fija. No se suman cargos al presupuesto con esta función; la revisión de carga multimedia se integra a las sesiones existentes. No se ha contratado ni pagado nada.

**Costo de producción/almacenamiento duradero: no cotizado.** El directorio local sirve para ejecutar y demostrar en un equipo con disco persistente. Algunos servicios gratuitos pueden borrar el filesystem al reiniciar, limitar cuota o cobrar por volúmenes/egreso. Antes de publicar para uso real hay que elegir almacenamiento persistente, definir retención/backup y validar precio con el proveedor. Por tanto, COP 0 es costo de caja del alcance de código y demo local, no promesa de hosting o almacenamiento perpetuo gratuito.

## 5. Verificación realizada y pendiente

**Pruebas ejecutadas en v5:** 17 pruebas backend aprobadas usando SQLite y archivos de prueba; incluye carga/escritura, firma/MIME/extensión, tamaño, cupos, propiedad, visibilidad privada/pública, portada única, borrado, protección contra rutas manipuladas y categoría existente obligatoria. Se observó una advertencia deprecada de Starlette/httpx. `python -m compileall -q app tests` aprobado. `npm run build` aprobado con Vite 7.3.6 (30 módulos). Después se aplicó el esquema de instalación nueva y se hizo un smoke test contra MySQL 8.0.46 local; la migración para una base existente solo se revisó estáticamente.

**No verificado:** no se aplicó la migración a una base existente; no se hizo E2E interactivo de navegador ni se probó con archivos reales decodificables completos; no se desplegó fuera del sandbox; no se comprobó persistencia tras reinicio, backup/restauración, cuota ni costo de almacenamiento productivo. El smoke de MySQL fue en una base local vacía y solo probó lecturas de noticias/categorías por el proxy. No demuestra la aceptación integral de D2/D3 ni del checklist completo.


### Smoke test de conexión local — 22 de noviembre de 2026

Se ejecutó `database/schema.sql` en MySQL 8.0.46 local del sandbox. FastAPI y Vite quedaron activos; la página del frontend, la raíz de la API y Swagger respondieron HTTP 200. A través del proxy de Vite, `GET /api/categorias/` y `GET /api/noticias/` llegaron a FastAPI/MySQL y devolvieron HTTP 200 con listas vacías. Esto demuestra conexión básica de lectura en una base nueva, no creación/autenticación de usuario, envío de noticias, carga multimedia, prueba E2E, migración de datos existentes ni despliegue. La base de prueba está aislada en el sandbox; categorías y cuenta Administrador siguen sin aprovisionar.
