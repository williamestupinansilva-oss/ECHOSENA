# EchoSena — Interfaz React v6 (entrega interna)

La interfaz React/Vite está en esta carpeta y consume la API FastAPI ubicada en `../backend`. El README raíz contiene la instalación general, configuración de MySQL y estructura del repositorio. La documentación de roles, medios, portada, costo y límites está en `../05_PLAN_CIERRE_T4/IMPLEMENTACION_MULTIMEDIA_Y_FUNCIONAMIENTO_INTERFACES.md`.

## Funciones de la interfaz

- Visitante: consulta noticias `PUBLICADO`, búsqueda, filtro por categoría y lectura de imágenes/video públicos.
- Usuario con sesión: registro público como Usuario, inicio de sesión/logout, envío de noticia con categoría existente obligatoria, previsualización de archivos, selección de portada, estado individual de cargas y reintento de adjuntos fallidos; consulta “Mis aportes”.
- Administrador previamente aprovisionado: cola de noticias pendientes, publicación o rechazo con motivo obligatorio y Centro de gestión con navegación por Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias.

El registro público no crea Administradores. La UI no expone gestión completa de categorías ni edición/eliminación de archivos después de enviados.

`database/seed.sql` contiene datos ficticios de demostración. En el entorno validado se cargaron 5 categorías, 5 reportes, 6 verificaciones, 6 evidencias y usuarios/noticias demo; sustituya estos datos por información aprobada antes de producción.

## API consumida

Además de `GET /api/noticias/`, `GET /api/noticias/{id}` y `GET /api/categorias/`, la UI usa:

- `POST /api/noticias/` para crear en `PENDIENTE` con `categoria_id`.
- `POST /api/medios-noticia` con `multipart/form-data` (`noticia_id`, `archivo`, `es_portada`).
- `GET /api/medios-noticia/noticia/{id}` y `GET /api/medios-noticia/{id}/archivo` para listar/leer adjuntos autorizados.
- `PATCH /api/medios-noticia/{id}/portada` para elegir una imagen ya adjunta.
- `PATCH /api/noticias/{id}/estado` para publicar o rechazar con motivo.

El router legado `imagenes_noticia` se conserva por compatibilidad; no realiza la carga real nueva.

## Ejecución local

1. Desde `backend/`, configure `backend/.env` a partir de `.env.example` con MySQL de prueba y un `JWT_SECRET` privado de al menos 32 bytes. Aplique manualmente las migraciones necesarias en orden y con respaldo previo, o inicialice la base nueva mediante `database/schema.sql`.
2. Instale `backend/requirements.txt`, active el entorno virtual e inicie `uvicorn app.main:app --reload` desde `backend/`.
3. Desde esta carpeta (`frontend/`), ejecute `npm install` y luego `npm run dev`. Vite reenvía `/api` a `http://127.0.0.1:8000`; `VITE_API_URL` puede definirse en `.env` si cambia la URL.
4. Abra la dirección que indique Vite, normalmente `http://localhost:5173`; Swagger suele estar en `http://127.0.0.1:8000/docs`.

Los formatos/tamaños admitidos son JPEG/JPG, PNG o WebP (hasta 5 imágenes de 5 MiB cada una), y MP4 o WebM (un video de hasta 50 MiB). El almacenamiento local usa `ECHOSENA_MEDIA_DIR` o el directorio predeterminado `backend/media/noticias`; debe excluirse del código/ZIP y no se considera almacenamiento durable para producción.

## Evidencia y límites

La evidencia histórica v5 registró `npm run build` y 17 pruebas. La validación vigente de esta entrega registra `npm run build` aprobado con Vite 7.3.6, 28 pruebas servidor con SQLite aprobadas y prueba E2E rápida HTTP aprobado contra una instancia levantada. También se realizó un recorrido interactivo autenticado en navegador con Usuario y Administrador: registro, inicio de sesión, creación de noticia, revisión editorial, catálogo público y Centro de gestión. La persistencia multimedia durable y el despliegue público quedan fuera de esta entrega interna.


## Estado final de la interfaz

El Centro de gestión administrativo está organizado con navegación interna por **Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias**. El Resumen muestra conteos y accesos rápidos; al seleccionar un módulo solo se presenta su formulario/listado y sus acciones. Esta estructura se comprobó visualmente en el navegador durante la sustentación interna.
