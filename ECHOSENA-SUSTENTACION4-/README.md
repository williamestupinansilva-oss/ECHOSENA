<div align="center">

<img src="https://upload.wikimedia.org/wikipedia/commons/8/83/Sena_Colombia_logo.svg" alt="Logosímbolo SENA" width="112">

# EchoSena

### Plataforma web para la gestión de noticias y verificación de información

**Proyecto formativo — SENA**

[![Python](https://img.shields.io/badge/Python-FastAPI-39A900?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/Interfaz-React-39A900?style=flat-square&logo=react&logoColor=white)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Compilación-Vite-646CFF?style=flat-square&logo=vite&logoColor=white)](https://vite.dev/)
[![MySQL](https://img.shields.io/badge/Database-MySQL-00758F?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Estado](https://img.shields.io/badge/Estado-En%20desarrollo-39A900?style=flat-square)]()

</div>

---

## 1. Acerca del proyecto

**EchoSena** es un proyecto de aplicación web orientado a la gestión de noticias y al proceso de verificación de información. Su propósito es organizar la publicación y consulta de noticias, así como los elementos relacionados con su revisión: reportes, verificaciones y evidencias.

La solución está organizada como una aplicación cliente-servidor:

- **Interfaz:** interfaz web desarrollada con React y Vite.
- **Servidor:** API REST desarrollada con Python y FastAPI.
- **Persistencia:** base de datos MySQL, con acceso mediante SQLAlchemy y PyMySQL.

> **Nota:** EchoSena es un proyecto formativo. Este repositorio no representa por sí mismo un producto oficial del SENA ni implica que la entidad respalde o certifique la aplicación.

## 2. Objetivos

- Centralizar la gestión de noticias y sus datos relacionados.
- Organizar la información por categorías.
- Permitir la gestión de comentarios e imágenes/videos asociados a noticias, con selección de categoría y portada de imagen.
- Gestionar reportes, verificaciones y evidencias.
- Proporcionar una API para la comunicación entre la interfaz web y la base de datos.

## 3. Funcionalidades y recursos contemplados

La API registra routers para los siguientes recursos:

| Recurso | Propósito |
|---|---|
| Usuarios | Gestión de información de usuarios. |
| Categorías | Organización de noticias por categorías. |
| Noticias | Gestión de publicaciones y sus datos. |
| Imágenes de noticias | Gestión de imágenes asociadas a publicaciones. |
| Medios de noticias v5 | Carga real de imágenes/videos, portada y acceso autorizado a archivos. |
| Comentarios | Gestión de comentarios relacionados con noticias. |
| Reportes | Registro y seguimiento de reportes. |
| Verificaciones | Gestión del proceso y resultado de verificación. |
| Evidencias | Registro de evidencias asociadas a verificaciones. |

La presencia de un módulo o ruta en el código no significa que toda su funcionalidad esté terminada o validada. El estado de implementación debe comprobarse mediante pruebas y criterios de aceptación.

## 4. Tecnologías

| Componente | Tecnología |
|---|---|
| Interfaz web | React 19 |
| Herramienta de desarrollo y construcción | Vite 7 |
| Lenguaje dla interfaz | JavaScript |
| Cliente HTTP | Fetch API (cliente propio en `frontend/src/services/api.js`) |
| Servidor | Python |
| Framework de API | FastAPI |
| ORM | SQLAlchemy |
| Controlador MySQL | PyMySQL |
| Validación y configuración | Pydantic / pydantic-configuración |
| Servidor ASGI | Uvicorn |
| Migraciones | Alembic (estructura inicial presente) |
| Pruebas | Pytest / HTTPX para servidor y prueba E2E rápida HTTP |
| Base de datos | MySQL |

## 5. Arquitectura general

```text
┌───────────────────────────────┐
│          USUARIO              │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│       interfaz                │
│       React + Vite             │
│                               │
│  Interfaz / componentes       │
│  Servicios HTTP (Axios)       │
└───────────────┬───────────────┘
                │ HTTP / API REST
                ▼
┌───────────────────────────────┐
│          servidor              │
│          FastAPI              │
│                               │
│  Routes → Controllers         │
│          → Schemas / Models   │
│          → Configuración DB   │
└───────────────┬───────────────┘
                │ SQLAlchemy
                ▼
┌───────────────────────────────┐
│          MySQL                │
│                               │
│  Usuarios, noticias,          │
│  categorías, reportes,        │
│  verificaciones y evidencias  │
└───────────────────────────────┘
```

## 6. Estructura del repositorio

```text
ECHOSENA/
│
├── 01_ANÁLISIS_INICIAL/
│   ├── PDF_RECIBIDOS/
│   └── PDF_CONVERSIONES_FUENTES/
│
├── 02_MODELOS/
│   ├── PDF_RECIBIDOS/
│   └── PDF_CONVERSIONES_FUENTES/
│
├── FUENTES_ORIGINALES/
│   ├── 01_ANÁLISIS_INICIAL/ (DOCX/XLSX/JPEG preservados)
│   └── 02_MODELOS/ (XLSX/PNG preservados)
│
├── servidor/
│   ├── app/
│   │   ├── config/
│   │   ├── controllers/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   └── main.py
│   ├── alembic/
│   ├── pruebas/
│   ├── .env.example
│   ├── alembic.ini
│   └── requeriments.txt
│
├── database/
│   ├── schema.sql
│   └── carga inicial.sql
│
├── interfaz/
│   ├── src/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── 03_DOCUMENTACION_DESARROLLO/
│   ├── interfaz_DOCS/
│   ├── servidor_DOCS/
│   ├── database_DOCS/
│   └── prueba_DOCS/
│
├── 04_MACKUPS/
│
├── 05_PLAN_CIERRE_T4/
│   ├── PLAN_DE_CIERRE_26_NOV_COP100000.md
│   ├── MATRIZ_CHECKLIST_12_CRITERIOS.md
│   └── ALCANCE_DIFERIDO_PARA_FUTURO.md
│
├── 06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/

├── .agents/
│   └── skills/
│
├── .AGENTS.md
├── .gitignore
├── DOCUMENTOS_Y_VIGENCIA.md
├── VALIDACION_Y_PENDIENTES.md
└── README.md
```

## 7. Requisitos previos

Antes de ejecutar el proyecto, se requiere disponer de:

- Python 3.
- Node.js y npm.
- MySQL Server.
- Git.
- Un gestor de base de datos MySQL, si se desea administrar la base de datos mediante interfaz gráfica.

Las versiones exactas deben validarse con los archivos de dependencias y el entorno de desarrollo utilizado.

## 8. Configuración y ejecución local

### 8.1. Obtener el proyecto

```bash
git clone <URL_DEL_REPOSITORIO>
cd ECHOSENA
```

### 8.2. Preparar la base de datos

1. Iniciar el servidor MySQL.
2. Crear la base de datos que se utilizará en el entorno local.
3. Ejecutar el script `database/schema.sql`.
4. Opcionalmente ejecutar `database/seed.sql` para cargar el conjunto pequeño de datos ficticios de demostración descrito abajo.

Ejemplo de creación:

```sql
CREATE DATABASE echosena_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 8.3. Configurar y ejecutar el servidor

Entrar al directorio:

```bash
cd servidor
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Linux:

```bash
source .venv/bin/activate
```

Activarlo en Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Crear `backend/.env` tomando como referencia `backend/.env.example`. La configuración carga ese archivo desde `backend/`, independientemente del directorio desde el que se inicie la API. No publicar contraseñas ni claves reales.

Para la conexión use **una** de estas formas:

1. **Variables separadas (recomendado):** `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` y `DB_PASSWORD`.
2. **URL completa:** `DATABASE_URL=mysql+pymysql://usuario:contraseña_codificada@host:3306/base_de_datos`.

Si se definen ambas, `DATABASE_URL` tiene prioridad. Al usar URL completa, codifique en URL los caracteres reservados de usuario o contraseña. `DB_ECHO` controla el registro de consultas SQL y queda desactivado por defecto.

Para comprobar la configuración sin conectarse ni modificar la base de datos, desde `backend/` ejecute:

```bash
python -c "from app.config.database import engine; print(engine.dialect.name, engine.url.render_as_string(hide_password=True))"
```

El resultado debe indicar el dialecto MySQL y ocultar la contraseña. Esta comprobación solo valida la configuración local. Para comprobar conectividad real, MySQL debe estar en ejecución y configurado; el proyecto no modifica el esquema automáticamente.

El archivo estándar `backend/requirements.txt` está en UTF-8 y puede instalarse con `pip install -r requirements.txt`. Se conserva `backend/requeriments.txt` como archivo legado de la entrega fuente; estaba guardado en UTF-16LE y no debe usarse para una instalación nueva.

Para una base existente, primero haga y compruebe un respaldo. Aplique manualmente y en orden `database/migrations/20261122_01_noticias_reportes.sql` y `database/migrations/20261122_02_medios_noticia.sql` con un cliente MySQL. Son scripts manuales, no se ejecutan automáticamente; la migración 01 no es idempotente y debe aplicarse una sola vez. Revise sus precondiciones y pruebe en una copia desechable. No aplique el esquema completo encima de tablas existentes. Para una base nueva, use `database/schema.sql` y, solo si necesita los registros de demostración, `database/seed.sql`.

Los archivos multimedia se guardan por defecto bajo `backend/media/noticias`, fuera de la carpeta estática dla interfaz. `ECHOSENA_MEDIA_DIR` puede cambiar el directorio. La carpeta de runtime está excluida del repositorio y del ZIP; configure permisos de escritura solo para el proceso de API y respalde por separado datos/archivos si corresponde.

`database/seed.sql` contiene datos sintéticos marcados `[DEMO]`/`[FICTICIA]`: dos usuarios con correo reservado `.invalid`, dos categorías de demostración, noticias en estados `PUBLICADO`, `PENDIENTE` y `RECHAZADO`, un comentario y un reporte. Los hashes de contraseña se generaron a partir de secretos aleatorios descartados: no hay credenciales de demo y no se crea una cuenta Administrador. La carga inicial no crea filas multimedia porque no incluye archivos binarios. Las categorías no están aprobadas como catálogo del producto; retire o reemplace estos registros por categorías acordadas antes de usar la aplicación con contenido real. El script evita duplicar sus propios registros al ejecutarse de nuevo, pero no sustituye la revisión de datos de una base existente.

Una vez resuelta la configuración y las dependencias, desde `backend/` se puede iniciar la API con:

```bash
uvicorn app.main:app --reload
```

La dirección y el puerto deben corresponder a la configuración local.

### 8.4. Configurar y ejecutar la interfaz

Abrir otra terminal y entrar al directorio:

```bash
cd interfaz
```

Instalar dependencias:

```bash
npm install
```

Crear el archivo `.env` a partir de `.env.example` si se requiere ajustar la URL de la API.

Iniciar el servidor de desarrollo:

```bash
npm run dev
```

Vite mostrará en la terminal la dirección local de la interfaz.

## 9. Documentación de la API

La aplicación FastAPI define el título **EchoSena API** y la versión **1.0.0**.

Cuando el servidor esté ejecutándose, la documentación interactiva de Swagger normalmente estará disponible en:

```text
http://127.0.0.1:8000/docs
```

La especificación OpenAPI también puede consultarse en:

```text
http://127.0.0.1:8000/openapi.json
```

Estas direcciones corresponden a la configuración local habitual; pueden cambiar si se modifica el host o el puerto.

## 10. Pruebas y calidad

La definición concreta del comportamiento se encuentra en [REGLAS_NEGOCIO_VERSION_INTERNA.md](REGLAS_NEGOCIO_VERSION_INTERNA.md). El procedimiento reproducible de prueba E2E rápida, respaldo y restauración está en [PRUEBAS_E2E_BACKUP.md](PRUEBAS_E2E_BACKUP.md). Los scripts ejecutables son `backend/tests/e2e_smoke.py`, `database/backup.sh` y `database/restore.sh`.

La suite `backend/tests/` incluye pruebas de configuración DB/seguridad y pruebas de integración con FastAPI/SQLite en memoria. En v5 también cubre carga/lectura de medios, permisos, límites de tamaño/cantidad, firma binaria inicial, portada y protección de rutas. El alcance de entrega y los comandos de verificación están resumidos en [CHECKLIST_ENTREGA_FINAL.md](CHECKLIST_ENTREGA_FINAL.md). No se incluye Vitest: la interfaz se valida mediante compilación, ejecución funcional y prueba E2E rápida HTTP.

Para ejecutar la suite desde `backend/`:

```bash
PYTHONPATH=. pytest -q
```

La validación final de esta entrega terminó con **28 pruebas aprobadas** (SQLite; una advertencia no bloqueante de Starlette/httpx). `python -m compileall -q backend/app backend/tests`, `npm run build` y la prueba E2E rápida HTTP también aprobaron. Estas pruebas no acreditan conectividad, ejecución de DDL ni persistencia en MySQL.

## 11. Estado y consideraciones actuales

Esta entrega es una versión interna funcional y demostrable. El registro almacena contraseñas con bcrypt; el inicio de sesión emite JWT; el alta pública asigna el rol Usuario; y las rutas protegidas verifican identidad y rol en el servidor. La regla implementada conserva solamente Usuario y Administrador. La v5 añade carga de imagen/video, categoría obligatoria, portada única, selección de portada, flujo Usuario/Administrador y almacenamiento local. Para una entrega local/sustentación, el alcance principal está validado. Antes de producción todavía se deben verificar, entre otros, los siguientes puntos:

- Validar las migraciones y la persistencia de medios en una copia real, desechable y autorizada de una base preexistente y en el entorno de destino. En esta actualización se aplicaron ambas migraciones en MySQL sobre una fixture sintética pre-migración; esa prueba no equivale a validar una base real. La prueba rápida sobre base nueva tampoco acredita migración real ni persistencia de uploads.
- La prueba de navegador realizada cubrió inicio de sesión, registro, creación de noticia, cola editorial y Centro de gestión; queda ampliar a archivos multimedia reales completos si se requiere una validación de producción.
- Probar `20261122_02_medios_noticia.sql` en una copia real y desechable de una base preexistente y comprobar persistencia de medios. La migración sí se ejecutó en la fixture sintética; no se probó en una copia real ni con archivos cargados, por lo que la durabilidad continúa pendiente.
- Configurar almacenamiento durable, cuota, respaldo/restauración, retención y costo de producción; el filesystem local/efímero puede perder archivos al reiniciar.
- Completar el procedimiento controlado y documentado para aprovisionar la primera cuenta Administrador; el autorregistro no permite asignar ese rol.
- Completar el catálogo y los datos de producto solo cuando estén aprobados; el carga inicial incluido es exclusivamente demostrativo.
- La instalación, respaldo, restauración y despliegue local están documentados; Docker/MySQL del equipo de entrega deben validarse en su máquina.

No se debe interpretar la documentación, los nombres de módulos o la estructura de carpetas como prueba de que una funcionalidad está terminada.

## 11.1. Autoridad documental y discrepancias pendientes

Las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` contienen únicamente PDFs organizados en `PDF_RECIBIDOS/` y `PDF_CONVERSIONES_FUENTES/`. Los 11 DOCX/XLSX/JPEG/PNG originales se preservan sin modificar en `FUENTES_ORIGINALES/`. El PDF recibido `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN.pdf` se declara vigente en su contenido y reemplaza el alcance anterior «Sin Autenticación», pese a conservar “SIN_inicio de sesión” en el nombre. `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/Reglas_de_Negocio_ECHOSENA.pdf` describe las reglas del esquema actual: RN-02 limita los roles a Usuario y Administrador, RN-03 asigna Usuario por defecto en el registro público y RN-22 documenta controles CRUD pendientes en la revisión.

Los requisitos y reglas identificados como anteriores/no vigentes son antecedentes. La lista de funcionalidades, el taller, la imagen de referencia, los diagramas, el diccionario, el MER y el MR no declaran por sí solos vigencia formal. Hay discrepancias de actores/roles y estados, entre ellas Verificador frente a Usuario/Administrador y `PUBLICADA` frente a `PUBLICADO`. Los archivos con sufijo `_DESDE_DOCX_ORIGINAL`, `_DESDE_XLSX_ORIGINAL` o `_DESDE_IMAGEN_ORIGINAL` son conversiones de la fuente y no reemplazan los PDFs recibidos; se conservaron ambas procedencias porque la paginación o el contenido pueden diferir.

Antes de alterar requisitos, esquema o comportamiento, siguen pendientes las decisiones sobre el rol Verificador, la semántica y visibilidad de `REPORTADO`, borrado en cascada, múltiples verificaciones y reportes anónimos. La v3 convirtió y organizó documentos; la v4 añadió el plan de cierre y la matriz de evaluación; la v5 implementa carga multimedia e interfaces mínimas por rol. El índice detallado está en [`DOCUMENTOS_Y_VIGENCIA.md`](DOCUMENTOS_Y_VIGENCIA.md); pruebas y límites están en [`VALIDACION_Y_PENDIENTES.md`](VALIDACION_Y_PENDIENTES.md) y en [`IMPLEMENTACION_MULTIMEDIA_Y_FUNCIONAMIENTO_INTERFACES.md`](05_PLAN_CIERRE_T4/IMPLEMENTACION_MULTIMEDIA_Y_FUNCIONAMIENTO_INTERFACES.md).

## 12. Correcciones y evidencia de validación de la copia aislada

Los cambios de seguridad y rutas de esta versión se hicieron en una copia aislada del ZIP vigente. El ZIP fuente original no fue modificado. Se añadieron autenticación JWT, hash bcrypt, autorregistro con rol Usuario forzado, perfil propio, autorización administrativa para CRUD de usuarios/categorías/reportes/verificaciones/evidencias, y controles de propiedad para noticias, comentarios e imágenes. Las noticias públicas se filtran a estado `PUBLICADO`; la moderación registra motivo de rechazo. Los comentarios tienen router independiente y el `usuario_id` se toma del token, no del cuerpo enviado por el cliente.

Se corrigió el default de reportes para coincidir con los valores de su ENUM. Para bases existentes se incluyen `database/migrations/20261122_01_noticias_reportes.sql` y la migración v5 `database/migrations/20261122_02_medios_noticia.sql`; son manuales y requieren respaldo/revisión. No se ejecutaron en la validación v5; la actualización de base de datos documentada abajo las aplicó después, en orden, sobre una fixture sintética desechable, no sobre una base existente del equipo. Para una base nueva, usar `database/schema.sql`.

**Histórico v3:** 11 pruebas Pytest con SQLite, compilación Python y compilación Vite aprobados. **Histórico v5:** 17 pruebas servidor aprobadas con SQLite (una advertencia no bloqueante por deprecación Starlette/httpx), `python -m compileall -q app tests` aprobado y compilación de Vite 7.3.6 aprobado. La prueba rápida de v5 consultó una base MySQL 8.0.46 recién creada y vacía mediante el proxy Vite→FastAPI→MySQL. En ese momento seguían pendientes migraciones sobre una base previa, flujos interactivos/E2E, prueba de archivos reales, despliegue externo, persistencia tras reinicio, respaldo/restauración y CRUD de todos los módulos; esta sección registra la comprobación posterior y acotada de la ruta de migración.

Para iniciar servidor, configure `backend/.env` con credenciales de una base de prueba y reemplace `JWT_SECRET` por un secreto aleatorio privado de al menos 32 bytes. La configuración rechaza claves más cortas y el marcador de ejemplo. Nunca use el marcador del `.env.example` en producción ni comparta el archivo `.env`.

### Verificación interna de base de datos, migraciones y seeds — 22 de noviembre de 2026

En el sandbox aislado, MySQL 8.0.46 aplicó `database/schema.sql` y creó nueve tablas con `utf8mb4`/`utf8mb4_unicode_ci`. La carga inicial produjo dos usuarios ficticios, dos categorías `[DEMO]`, tres noticias ficticias en estados `PUBLICADO`, `PENDIENTE` y `RECHAZADO`, un comentario y un reporte; su segunda ejecución mantuvo los mismos conteos. En una base de prueba separada se simuló un esquema previo, se insertaron filas sintéticas y se ejecutaron ambas migraciones originales en orden: los registros existentes permanecieron, `motivo_rechazo` quedó creado, el default de reportes quedó `Pendiente` y se verificaron tabla, índice y FK de medios.

FastAPI y Vite se iniciaron en `127.0.0.1` con un usuario MySQL de solo lectura. La página dla interfaz y `/docs` respondieron HTTP 200; por el proxy, categorías devolvió dos registros demo y noticias devolvió una sola publicación pública (pendientes y rechazadas no se expusieron al visitante anónimo). La suite servidor histórica aprobó **17 pruebas** con una advertencia de deprecación Starlette/httpx; `compileall` y `npm run build` aprobaron, con 30 módulos transformados por Vite 7.3.6.

**Límites y pendientes:** el esquema previo fue una fixture sintética, no una copia de la base del equipo; no se accedió a producción ni a servicios compartidos. No se hizo recorrido interactivo E2E, carga de archivos ni despliegue externo. La auditoría de npm reportó dos vulnerabilidades altas en `vite` y `source-map-js`; no se actualizaron paquetes ni se ejecutó `npm audit fix`.

## 13. Documentación complementaria

- `01_ANÁLISIS_INICIAL/`: PDFs recibidos y exportaciones etiquetadas desde las fuentes originales.
- `02_MODELOS/`: PDFs recibidos y exportaciones etiquetadas de los modelos/diccionario.
- `FUENTES_ORIGINALES/`: DOCX/XLSX/JPEG/PNG editables y de referencia preservados; esta carpeta no sustituye las referencias PDF recibidas.
- `03_DOCUMENTACION_DESARROLLO/`: documentación técnica por componente; consulte [`database_DOCS/BASE_DE_DATOS_MIGRACIONES_SEEDS.md`](03_DOCUMENTACION_DESARROLLO/database_DOCS/BASE_DE_DATOS_MIGRACIONES_SEEDS.md) para el esquema, las migraciones y el carga inicial ficticio.
- `04_MACKUPS/`: espacio destinado a maquetas y recursos de diseño.
- `05_PLAN_CIERRE_T4/`: plan hasta el 26 de noviembre, presupuesto propuesto de COP 100.000, matriz de los 12 criterios, decisiones de dominio diferidas y documentación v5 de carga multimedia, interfaces y costo.
- `06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/`: bitácoras cronológicas de cambios importantes y de las verificaciones internas realizadas.
- `.agents/skills/`: habilidades especializadas para apoyar tareas de desarrollo con agentes compatibles.

## 13.1. Plan de cierre T4 y checklist ADSO

- [Plan de cierre hasta el 26 de noviembre y presupuesto COP 100.000](05_PLAN_CIERRE_T4/PLAN_DE_CIERRE_26_NOV_COP100000.md)
- [Matriz de brechas, acciones y evidencias para los 12 criterios](05_PLAN_CIERRE_T4/MATRIZ_CHECKLIST_12_CRITERIOS.md)
- [Alcance y decisiones propuestas para el futuro](05_PLAN_CIERRE_T4/ALCANCE_DIFERIDO_PARA_FUTURO.md)
- [Carga multimedia: funcionamiento por rol, límites, costo y verificación v5](05_PLAN_CIERRE_T4/IMPLEMENTACION_MULTIMEDIA_Y_FUNCIONAMIENTO_INTERFACES.md)

Los estados de la matriz separan lo observado de lo pendiente. El plan no demuestra por sí mismo cumplimiento de los 12 criterios, despliegue, MySQL real, evidencia oral ni aprobación del jurado.

## 14. Identidad visual

La presentación de este README toma como referencia el uso del blanco como fondo predominante y el verde institucional SENA (`#39A900`) como color de acento, de acuerdo con el Manual de Identidad Visual SENA 2024.

El logosímbolo se muestra como referencia visual externa y no debe deformarse, recolorearse ni alterarse. Para usos institucionales formales, debe consultarse y utilizarse el recurso vigente publicado por el SENA.

**Manual de Identidad Visual SENA 2024:**  
https://www.sena.edu.co/es-co/Documents/MANUAL_IDENTIDAD_VISUAL_SENA_2024.pdf

---

<div align="center">

**ECHOSENA · Proyecto formativo**

Desarrollo de software · Gestión de noticias · Verificación de información

</div>


## Manual de arranque detallado

Para una guía paso a paso con rutas exactas, comandos para Windows PowerShell, Linux y macOS, Docker Compose, MySQL, carga inicial, creación del Administrador temporal, pruebas de API y solución de errores, consulte [`MANUAL_ARRANQUE_SUPER_DETALLADO.md`](./MANUAL_ARRANQUE_SUPER_DETALLADO.md).

La configuración Docker se encuentra en `docker-compose.yml`, `backend/Dockerfile` y `frontend/Dockerfile`. El Administrador temporal se crea con `backend/scripts/create_admin.py`; su contraseña se entrega únicamente mediante una variable de entorno de la sesión y no se guarda en el proyecto.


## Estado final de la entrega interna — 25 de noviembre de 2026

Esta es la referencia vigente para la sustentación. El panel administrativo fue reorganizado con navegación interna por módulos: **Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias**. El resumen muestra conteos y accesos directos; solo se presenta el módulo seleccionado, evitando una pantalla administrativa extensa y confusa.

La verificación final realizada en el sandbox fue:

- `28 passed` en `PYTHONPATH=backend pytest -q backend/tests`.
- `python -m compileall -q backend/app backend/tests` aprobado.
- `npm run build` aprobado con Vite 7.3.6.
- `ECHOSENA_ADMIN_PASSWORD=... python backend/tests/e2e_smoke.py` aprobado: comprobación de disponibilidad, inicio de sesión y CRUD de categorías, verificaciones y evidencias.
- Recorrido interactivo en navegador aprobado: catálogo público, registro de Usuario, inicio de sesión de Usuario, creación de noticia pendiente, inicio de sesión de Administrador, publicación editorial y operaciones del Centro de gestión.
- Conteos visibles en la sesión administrativa demo: 7 usuarios, 5 categorías, 5 reportes, 6 verificaciones y 6 evidencias.

No se incluye Vitest ni se agregan pruebas unitarias dla interfaz. La interfaz se valida con compilación, recorrido funcional y prueba E2E rápida HTTP, tal como se definió para esta entrega.

Para el guion práctico de demostración consulte [`GUIA_SUSTENTACION_FINAL.md`](GUIA_SUSTENTACION_FINAL.md).


## Carpeta de sustentación

La carpeta [`SUSTENTACION/`](SUSTENTACION/) organiza los criterios D1–D5, el backlog final con avance reproducible del 75%, el plan de implantación, las evidencias técnicas, QA, respaldo, manuales y reflexión del equipo. El orden de exposición está en [`ORDEN_DE_LA_SUSTENTACION.md`](ORDEN_DE_LA_SUSTENTACION.md).

El documento [`SUSTENTACION/DECISIONES_TECNICAS_REQUISITOS_REGLAS.md`](SUSTENTACION/DECISIONES_TECNICAS_REQUISITOS_REGLAS.md) explica de forma concisa los requisitos, reglas de negocio, decisiones técnicas, colorimetría, tipografía y evidencia visual real.
