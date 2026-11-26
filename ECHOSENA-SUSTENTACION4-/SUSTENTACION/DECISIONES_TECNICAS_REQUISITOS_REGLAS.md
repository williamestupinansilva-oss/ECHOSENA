# EchoSena — requisitos, decisiones y reglas explicadas

**Propósito:** documento de respuesta rápida para la sustentación. Explica qué se decidió, por qué se decidió y qué evidencia lo respalda.

> **Respuesta corta para la instructora:** EchoSena es una aplicación web formativa que organiza noticias y su revisión. Se eligieron React/Vite para una interfaz rápida, FastAPI para una API clara y validable, y MySQL porque el dominio tiene relaciones entre usuarios, noticias, categorías, reportes, verificaciones y evidencias. El sistema separa Usuario y Administrador, publica solo contenido revisado y deja evidencia de pruebas, respaldo y reglas.

---

## 1. Requisitos del proyecto

| Requisito | Implementación | Por qué existe |
|---|---|---|
| Consultar noticias | Catálogo público, búsqueda y filtro por categoría | Permite leer información ya revisada sin iniciar sesión. |
| Registrar usuarios | Registro público con rol `Usuario` | Permite participación sin entregar privilegios administrativos. |
| Crear noticias | Usuario autenticado crea noticias con categoría | Formaliza el aporte y permite revisión posterior. |
| Revisar publicaciones | Cola editorial del Administrador | Evita mostrar contenido no revisado. |
| Publicar/rechazar | Cambio de estado y motivo obligatorio al rechazar | Hace visible la decisión editorial y conserva trazabilidad. |
| Gestionar categorías | CRUD administrativo | Mantiene una clasificación controlada para las noticias. |
| Gestionar reportes | Estados Pendiente/Aceptado/Rechazado | Permite dar seguimiento a alertas de la comunidad. |
| Verificar información | Verificación asociada a una noticia | Organiza el resultado de la revisión. |
| Registrar evidencias | Evidencia asociada a una verificación | Permite respaldar por qué se tomó una decisión. |
| Proteger cuentas | JWT, roles y hash de contraseña | Evita acceso no autorizado y privilegios por autorregistro. |
| Evitar mensajes técnicos | Handlers globales y traducción de errores | El usuario recibe una explicación clara y no una traza. |
| Respaldar información | Scripts de respaldo/restauración y checksum | Permite recuperar datos y comprobar integridad. |
| Comprobar calidad | Pytest, compileall, compilación y prueba E2E rápida | Entrega evidencia verificable, no solo una demo visual. |

---

## 2. Decisiones técnicas y por qué

### React 19

**Decisión:** usar React para la interfaz.

**Por qué:** permite separar vistas públicas, formularios, cola editorial y Centro de gestión en componentes manejables. También permite actualizar solo la sección necesaria cuando cambia el estado de una operación.

### Vite 7

**Decisión:** usar Vite como herramienta de desarrollo y compilación.

**Por qué:** ofrece arranque rápido, proxy `/api` para desarrollo y un compilación reproducible. La versión final fue compilada correctamente con `npm run build`.

### JavaScript y Fetch API

**Decisión:** mantener JavaScript/JSX y un cliente HTTP pequeño basado en Fetch API.

**Por qué:** el proyecto no necesita una capa HTTP compleja. `frontend/src/services/api.js` centraliza URL, headers, token y mensajes de error sin duplicar lógica en cada vista.

### FastAPI

**Decisión:** usar FastAPI en el servidor.

**Por qué:** permite declarar rutas, esquemas y validaciones de forma explícita; genera Swagger/OpenAPI y facilita pruebas con HTTPX. También permite centralizar errores y dependencias de autenticación.

### SQLAlchemy + PyMySQL

**Decisión:** usar SQLAlchemy como ORM y PyMySQL como controlador.

**Por qué:** el ORM separa la lógica de la base de datos del código de las rutas y permite trabajar con SQLite en pruebas y MySQL en el entorno previsto. PyMySQL conecta la API con MySQL mediante Python.

### MySQL relacional

**Decisión:** usar MySQL y no NoSQL.

**Por qué:** las entidades tienen relaciones claras: una noticia pertenece a una categoría y un usuario; una verificación pertenece a una noticia; una evidencia pertenece a una verificación. Las claves foráneas y restricciones ayudan a evitar registros huérfanos. No se añadió NoSQL porque no existe un requisito que lo justifique.

### JWT

**Decisión:** usar tokens JWT para la sesión.

**Por qué:** la API puede identificar al usuario en cada solicitud sin confiar en un identificador enviado por el navegador. El token permite validar autenticación y rol en el servidor.

### Bcrypt/hash de contraseñas

**Decisión:** no guardar contraseñas en texto plano.

**Por qué:** si alguien obtiene una copia de la tabla, no debe encontrar las contraseñas directamente. La cuenta Administrador demo se crea con una variable temporal y no se guarda en el código.

### Docker Compose

**Decisión:** incluir Docker para levantar base, API y interfaz de manera repetible.

**Por qué:** reduce diferencias entre equipos y documenta los servicios necesarios. Es una ruta de instalación para demo; debe validarse con Docker Engine en el equipo de entrega antes de afirmar que está desplegado allí.

### SQLite en pruebas

**Decisión:** usar SQLite en memoria para parte de la suite servidor.

**Por qué:** permite pruebas rápidas, aisladas y repetibles sin alterar una base compartida. No reemplaza la validación de MySQL; por eso también existe prueba E2E rápida HTTP contra una instancia levantada.

### Organización del Centro de gestión

**Decisión:** separar el panel en Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias.

**Por qué:** mostrar todos los CRUD simultáneamente confundía y alargaba la pantalla. Las pestañas reducen carga visual, mantienen las operaciones y hacen evidente dónde está trabajando el Administrador.

---

## 3. Decisiones visuales

### Colorimetría

| Uso | Decisión | Justificación |
|---|---|---|
| Fondo | Marfil/blanco cálido | Reduce la sensación de pantalla técnica y mejora lectura prolongada. |
| Verde principal | Verde institucional y verde de verificación | Comunica participación, aprobación y relación con el contexto SENA sin afirmar respaldo institucional. |
| Azul oscuro/verde petróleo | Títulos y textos principales | Mantiene contraste y transmite confianza sin saturar la interfaz. |
| Verde suave | Estados positivos y callouts | Diferencia acciones aprobadas sin usar colores agresivos. |
| Rojo ladrillo | Acciones destructivas y errores | Advierte riesgo; se usa solo donde la acción requiere cuidado. |
| Ámbar | Estados de revisión o atención | Indica que algo requiere revisión, no necesariamente que sea un error. |

Los colores se usan con texto y etiquetas, no únicamente con color, para que el estado siga siendo comprensible.

### Tipografía

- **Newsreader/Georgia serif (`--font-display`):** títulos y mensajes editoriales. Se eligió porque recuerda a una publicación o medio informativo y diferencia la identidad editorial.
- **IBM Plex Sans/system sans (`--font-ui`):** botones, formularios, tablas y navegación. Se eligió por legibilidad en tamaños pequeños y lectura rápida de acciones.

La combinación separa visualmente el contenido editorial de los controles operativos.

### Jerarquía y usabilidad

- El título comunica el propósito de la vista.
- El texto introductorio explica qué se puede hacer.
- Los botones primarios se reservan para la acción principal.
- Las acciones destructivas tienen otro color y confirmación.
- Las métricas del Resumen funcionan como accesos directos.
- Cada módulo administrativo tiene descripción breve y opción para volver al Resumen.
- El diseño se adapta a pantallas pequeñas mediante estilos adaptable.

---

## 4. Reglas de negocio vigentes

1. Toda cuenta creada desde el registro público nace como `Usuario`.
2. Solo `Administrador` puede gestionar usuarios, categorías, reportes, verificaciones y evidencias.
3. Una noticia nueva nace como `PENDIENTE`.
4. Solo el Administrador puede publicar o rechazar desde la cola editorial.
5. Rechazar exige un motivo no vacío.
6. Solo `PUBLICADO` aparece en el catálogo público.
7. La noticia exige categoría existente, título y contenido.
8. Los archivos se validan por tipo y tamaño en interfaz y servidor.
9. Un reporte nace `Pendiente` y lo gestiona el Administrador.
10. Una verificación pertenece a una noticia existente.
11. Una evidencia pertenece a una verificación existente; el nombre es obligatorio y la URL es opcional.
12. Los estados de verificación son `PENDIENTE`, `VERIFICADA`, `FALSA` y `RECTIFICADA`.
13. El Administrador activo no puede eliminar su propia cuenta.
14. Antes de restaurar un respaldo se exige confirmación explícita.
15. Los datos `[DEMO]` y `[FICTICIA]` son sintéticos y no deben presentarse como noticias reales.

La fuente ampliada de estas reglas es `REGLAS_NEGOCIO_VERSION_INTERNA.md`.

---

## 5. Evidencia visual real

Las siguientes capturas fueron tomadas durante el recorrido del proyecto en vivo y se copiaron dentro del proyecto para que los `.md` no dependan de rutas externas.

### Inicio de sesión del Administrador

![Inicio de sesión del Administrador](RECURSOS_CAPTURAS/login_administrador.webp)

### Resumen del Centro de gestión

![Resumen del Centro de gestión](RECURSOS_CAPTURAS/resumen_centro_gestion.webp)

### Módulo Categorías

![Módulo administrativo de Categorías](RECURSOS_CAPTURAS/modulo_categorias.webp)

### Módulo Reportes

![Módulo administrativo de Reportes](RECURSOS_CAPTURAS/modulo_reportes.webp)

---

## 6. Respuestas breves para evitar confusión

**¿Es una red social?** No. Es una plataforma formativa para organizar noticias, revisión editorial y evidencias.

**¿El registro crea administradores?** No. Siempre crea `Usuario`; el Administrador se provisiona de manera controlada.

**¿Por qué una noticia no aparece inmediatamente?** Porque nace pendiente y solo se muestra públicamente después de la revisión.

**¿Por qué no hay IoT?** El alcance actual es web. No se debe presentar una aplicación móvil nativa o IoT que no exista.

**¿Está en producción?** No. Está lista como versión interna demostrable. Producción exige validar despliegue público, secretos, almacenamiento durable y operación MySQL.

**¿Qué demuestra la prueba E2E?** Que una instancia levantada responde disponibilidad, permite inicio de sesión y ejecuta operaciones CRUD seleccionadas por HTTP. Se complementa con el recorrido manual del navegador.

**¿Qué significa 75%?** Es el resultado de puntuar de forma explícita los 12 criterios; refleja avance de entrega interna, no una promesa de producción.

---

## 7. Evidencia y límite

La documentación respalda las decisiones con archivos, reglas, pruebas y capturas reales. Cuando una comprobación depende de Docker, MySQL o una URL pública del equipo de entrega, se declara como pendiente de validación y no como funcionalidad ya demostrada.
