# EchoSena — Orden de la sustentación

**Versión:** entrega interna funcional
**Fecha de preparación:** 25 de noviembre de 2026
**Integrantes:** Willyam, Suns y Monroy

---

## 0. Recomendación principal: todos deben saber todo

Aunque este documento asigna un responsable principal para ordenar la exposición, se recomienda fuertemente que **Willyam, Suns y Monroy conozcan el proyecto completo y puedan explicar los 12 criterios**. El jurado puede hacer una pregunta dirigida a una persona diferente de quien presentó el criterio, puede interrumpir el orden planeado o puede pedir que otro integrante continúe una demostración. Ningún integrante debe responder: «eso lo sabe mi compañero» sin intentar explicar primero la arquitectura, la evidencia y el límite correspondiente.

Cada integrante debe poder:

- Explicar qué problema resuelve EchoSena y cuál es el alcance real de la versión interna.
- Ubicar físicamente los archivos importantes del proyecto.
- Ejecutar o explicar el arranque con Docker y sin Docker.
- Explicar la relación entre React/Vite, FastAPI, SQLAlchemy, PyMySQL y MySQL.
- Diferenciar interfaz, servidor, base de datos, carga inicial, migración, prueba automatizada, prueba E2E rápida y recorrido manual.
- Explicar los roles `Usuario` y `Administrador`, cómo se crea cada uno y por qué el registro público no permite crear administradores.
- Explicar el flujo de una noticia desde su creación hasta su publicación o rechazo.
- Explicar el Centro de gestión y sus módulos: Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias.
- Explicar qué se comprobó realmente, qué se comprobó solo en SQLite y qué todavía depende del equipo de entrega o de producción.
- Reconocer los límites sin inventar funcionalidades, datos, despliegues o pruebas que no se hayan realizado.
- Responder preguntas de seguridad, validación, integridad referencial, respaldo, restauración, despliegue y trabajo en equipo.

La sustentación debe mostrar dominio técnico y honestidad. Es preferible decir «en esta versión interna está validado así; para producción queda pendiente esto» que afirmar que una funcionalidad está lista cuando la evidencia no existe.

---

## 1. Conocimientos obligatorios antes del día de la sustentación

### 1.1. Producto y alcance

Todos deben saber explicar que EchoSena es una plataforma web para gestionar noticias y apoyar la verificación de información. La versión presentada contiene:

- Catálogo público de noticias publicadas.
- Registro e inicio de sesión.
- Rol `Usuario` para quien se registra públicamente.
- Rol `Administrador` para la moderación y la gestión interna.
- Creación de noticias por usuarios.
- Cola editorial para revisar noticias pendientes.
- Publicación o rechazo con motivo.
- Reportes, verificaciones y evidencias.
- Carga opcional de imágenes y videos en el flujo de noticias.
- Mensajes de error generales en español.
- Datos demo sintéticos para la sustentación.

También deben conocer los límites:

- Es una versión interna funcional, no una plataforma de producción pública.
- Los datos demo marcados `[DEMO]` o `[FICTICIA]` no representan información real.
- Docker/MySQL del equipo de entrega deben validarse en la máquina donde se hará la sustentación.
- El almacenamiento multimedia local no equivale a almacenamiento durable de producción.
- No se incluye Vitest; la interfaz se valida con compilación, recorrido funcional y prueba E2E rápida HTTP.

### 1.2. Arquitectura que todos deben poder dibujar

La explicación mínima debe ser:

```text
Navegador
   ↓
Interfaz React 19 + Vite 7
   ↓  solicitudes HTTP /api
Servidor FastAPI
   ↓
SQLAlchemy + PyMySQL
   ↓
MySQL en el entorno objetivo
```

En desarrollo, Vite usa un proxy para enviar `/api` al servidor. El servidor valida autenticación, roles, datos y permisos; la interfaz no es la autoridad de seguridad. La API expone documentación Swagger normalmente en `/docs`.

Archivos que todos deben ubicar:

| Archivo o carpeta | Qué deben explicar |
|---|---|
| `frontend/src/App.jsx` | Vistas, flujo de roles y Centro de gestión. |
| `frontend/src/styles.css` | Estilos globales y navegación visual del panel administrativo. |
| `frontend/src/services/api.js` | Cliente HTTP y operaciones de la interfaz. |
| `backend/app/main.py` | Creación de FastAPI, rutas, comprobación de disponibilidads y errores globales. |
| `backend/app/routes/` | Endpoints por recurso y autorización. |
| `backend/tests/` | Pruebas servidor y cobertura de CRUD. |
| `backend/tests/e2e_smoke.py` | Prueba E2E rápida por HTTP contra una instancia levantada. |
| `database/schema.sql` | Tablas, relaciones y restricciones iniciales. |
| `database/seed.sql` | Datos sintéticos de demostración. |
| `database/migrations/` | Cambios manuales para bases existentes. |
| `database/backup.sh` | Generación de respaldo y checksum. |
| `database/restore.sh` | Restauración protegida con confirmación. |
| `docker-compose.yml` | Orquestación de MySQL, servidor y interfaz. |
| `MANUAL_ARRANQUE_SUPER_DETALLADO.md` | Arranque con Docker y sin Docker. |
| `CHECKLIST_ENTREGA_FINAL.md` | Verificaciones antes de la demo. |

### 1.3. Roles y seguridad

Todos deben saber contestar lo siguiente:

1. El registro público asigna siempre `Usuario`.
2. La cuenta `Administrador` se aprovisiona de forma controlada con `backend/scripts/create_admin.py` y una variable temporal de entorno.
3. El servidor verifica el token JWT y el rol en cada ruta protegida.
4. Ocultar un botón en React no reemplaza la autorización del servidor.
5. Las contraseñas se almacenan con hash, no como texto plano.
6. Los secretos reales no deben estar en `.env.example`, el código ni el ZIP.
7. El administrador activo no puede eliminar su propia cuenta desde el servidor.
8. Un error de autenticación, autorización, validación o recurso inexistente se presenta con un mensaje general entendible.

### 1.4. Pruebas que todos deben conocer

La última verificación registrada contiene:

- **28 pruebas servidor aprobadas.**
- `python -m compileall -q backend/app backend/tests` aprobado.
- `npm run build` aprobado con Vite 7.3.6.
- Prueba E2E rápida por HTTP aprobado para comprobación de disponibilidad, inicio de sesión y CRUD de categorías, verificaciones y evidencias.
- Recorrido manual de navegador aprobado con Usuario y Administrador.

La advertencia registrada es una deprecación no bloqueante de Starlette/httpx. No debe ocultarse, pero tampoco debe presentarse como un fallo funcional.

---

## 2. Reparto recomendado de los 12 criterios

La matriz base contiene 12 criterios. El reparto se hace según la instrucción del equipo: **Monroy recibe los criterios más sencillos de explicar; Suns y Willyam se reparten el resto de manera equitativa**.

| Criterio | Tema | Responsable principal | Apoyo obligatorio |
|---:|---|---|---|
| 1 | Backlog, porcentaje, justificación y retrospectiva T1–T4 | **Willyam** | Suns y Monroy |
| 2 | Plan de implantación con secuencia, responsables y éxito | **Suns** | Willyam y Monroy |
| 3 | Sistema integrado interfaz + servidor + base relacional | **Monroy** | Willyam y Suns |
| 4 | Errores robustos e integridad referencial | **Willyam** | Suns y Monroy |
| 5 | Roles, permisos y código organizado | **Suns** | Willyam y Monroy |
| 6 | IoT/Móvil, si aplica | **Monroy** | Todos |
| 7 | Despliegue fuera de local y configuración por ambiente | **Willyam** | Suns |
| 8 | Manual técnico y manual de usuario con capturas | **Suns** | Willyam y Monroy |
| 9 | Respaldos y migración de datos | **Monroy** | Willyam y Suns |
| 10 | Plan de QA, métricas y análisis estático | **Willyam** | Suns y Monroy |
| 11 | Informe final de verificación de calidad | **Suns** | Willyam y Monroy |
| 12 | Explicación individual y reflexión T1–T4 | **Los tres** | Participación conjunta |

### Resumen de cargas

- **Willyam:** criterios 1, 4, 7 y 10.
- **Suns:** criterios 2, 5, 8 y 11.
- **Monroy:** criterios 3, 6, 9 y 12.
- **Los tres:** conocen los 12 criterios, participan en preguntas cruzadas y apoyan la demostración funcional.

La distribución es equitativa: cuatro criterios principales por persona. El criterio 12 tiene responsable de coordinación, pero la reflexión debe ser respondida por los tres.

La carpeta `SUSTENTACION/` contiene el material por dimensión D1–D5, el backlog con porcentaje, capturas reales y el documento [`DECISIONES_TECNICAS_REQUISITOS_REGLAS.md`](SUSTENTACION/DECISIONES_TECNICAS_REQUISITOS_REGLAS.md), que resume requisitos, reglas, decisiones y justificaciones visuales.

---

# 3. Desarrollo específico de cada criterio

## Criterio 1 — Backlog final, porcentaje, justificación y retrospectiva T1–T4

**Responsable:** Willyam.

### Qué debe explicar Suns

- Qué trabajo se planificó inicialmente y cómo se transformó en funcionalidades verificables.
- Cómo se separan tareas terminadas, parciales, pendientes y diferidas.
- Qué denominador se utiliza para calcular el porcentaje. El porcentaje debe ser reproducible: no debe depender de una impresión personal.
- Qué funcionalidades quedaron listas: autenticación, roles, noticias, cola editorial, CRUD administrativos, carga inicial, pruebas, respaldo/restauración documentados y panel reorganizado.
- Qué funcionalidades son parciales o de infraestructura: Docker/MySQL del equipo, despliegue público, almacenamiento multimedia durable y validaciones de producción.
- Qué se aprendió durante T1, T2, T3 y T4 sin inventar fechas o acontecimientos.
- Qué decisiones cambiaron el alcance: pasar de una maqueta/estructura inicial a una versión funcional interna con servidor, interfaz, seeds y pruebas.

### Evidencia que debe mostrar

- `CHECKLIST_ENTREGA_FINAL.md`.
- `VALIDACION_Y_PENDIENTES.md`.
- `README.md` y `GUIA_SUSTENTACION_FINAL.md`.
- Backlog o tabla que el equipo haya validado antes de la exposición.
- Relación entre tareas y archivos/pruebas que demuestran cada tarea.

### Preguntas probables

- ¿Cómo calcularon el porcentaje?
- ¿Qué criterio usaron para declarar una tarea terminada?
- ¿Qué quedó pendiente y por qué?
- ¿Qué evidencia demuestra el trabajo de cada trimestre?
- ¿Qué diferencia hay entre una funcionalidad implementada y una funcionalidad desplegada en producción?

### Respuesta segura

«El porcentaje se calcula sobre una lista explícita de entregables, no sobre una estimación subjetiva. La versión interna tiene las funciones demostradas en el checklist; los pendientes de infraestructura y producción se mantienen identificados y no se presentan como terminados».

---

## Criterio 2 — Plan de implantación con secuencia, responsables y éxito

**Responsable:** Suns.

### Qué debe explicar Willyam

Debe presentar una secuencia que otra persona pueda repetir:

1. Obtener y descomprimir/clonar el proyecto.
2. Elegir ruta Docker o ruta nativa.
3. Configurar variables sin exponer secretos.
4. Crear la base y aplicar esquema/carga inicial.
5. Levantar servidor y interfaz.
6. Crear o provisionar el Administrador de forma controlada.
7. Verificar comprobación de disponibilidad y Swagger.
8. Ejecutar pruebas automatizadas.
9. Ejecutar prueba E2E rápida HTTP.
10. Hacer recorrido de navegador.
11. Realizar respaldo si los datos deben conservarse.
12. Tener una reversa o procedimiento de limpieza para una demo.

### Evidencia

- `MANUAL_ARRANQUE_SUPER_DETALLADO.md`.
- `docker-compose.yml`.
- `backend/Dockerfile` y `frontend/Dockerfile`.
- `.env.example` de servidor y interfaz.
- Comandos y criterios de aceptación del checklist.

### Preguntas probables

- ¿Cómo sabe el equipo que el despliegue fue exitoso?
- ¿Qué ocurre si MySQL tarda en iniciar?
- ¿Qué diferencia hay entre `docker compose down` y `docker compose down -v`?
- ¿Cómo se crea el Administrador sin dejar la contraseña en el repositorio?
- ¿Cómo se devuelve el sistema a un estado limpio para repetir la demo?

### Punto crítico

No afirmar que Docker fue probado en la máquina del jurado si no se ejecutó allí. Explicar que la configuración está implementada y documentada, pero la validación final de Docker/MySQL depende del equipo de entrega.

---

## Criterio 3 — Sistema integrado interfaz + servidor + base relacional

**Responsable:** Monroy.

### Qué debe explicar Suns

- Cómo el usuario interactúa con React.
- Cómo `frontend/src/services/api.js` envía solicitudes HTTP.
- Cómo Vite reenvía `/api` al servidor.
- Cómo FastAPI recibe, valida y autoriza la solicitud.
- Cómo SQLAlchemy transforma la operación en acceso a la base.
- Cómo MySQL almacena usuarios, noticias, categorías, reportes, verificaciones y evidencias.
- Qué significa que una noticia pase de `PENDIENTE` a `PUBLICADO`.
- Cómo se comprobó la cadena completa: navegador → interfaz → API → persistencia → respuesta.

### Demostración recomendada

1. Mostrar catálogo público.
2. Iniciar sesión.
3. Crear una noticia.
4. Mostrar que aparece pendiente para la cola editorial.
5. Entrar como Administrador.
6. Publicar la noticia.
7. Volver al catálogo y demostrar que aparece publicada.

### Preguntas probables

- ¿Por qué MySQL y no NoSQL?
- ¿Dónde se valida la categoría?
- ¿Por qué la noticia no aparece públicamente antes de ser publicada?
- ¿Qué pasa si la API está caída?
- ¿Cómo se evita que la interfaz modifique directamente la base?

### Respuesta clave

«MySQL es suficiente porque el dominio tiene relaciones claras entre usuarios, noticias, categorías, reportes, verificaciones y evidencias. La interfaz nunca accede directamente a la base; toda operación pasa por FastAPI, validación y autorización».

---

## Criterio 4 — Errores robustos e integridad referencial

**Responsable:** Willyam.

### Qué debe explicar Willyam

Debe diferenciar capas de error:

- **Validación:** campos faltantes, formatos incorrectos, estados inválidos, archivos no permitidos.
- **Autenticación:** token ausente, inválido o sesión expirada.
- **Autorización:** usuario intentando una acción de Administrador.
- **Recurso inexistente:** noticia, categoría, reporte, verificación o evidencia que no existe.
- **Conflicto:** correo duplicado u operación que viola una regla.
- **Error interno:** se registra internamente sin mostrar trazas técnicas al usuario.

En integridad referencial debe explicar que las relaciones se validan antes de crear registros dependientes:

- Una noticia necesita una categoría existente.
- Un reporte necesita una noticia válida y un usuario asociado.
- Una verificación necesita una noticia existente.
- Una evidencia necesita una verificación existente.

### Pruebas a mencionar

- Inicio de sesión con credenciales inválidas.
- Acceso sin autenticación.
- Acceso con rol insuficiente.
- ID inexistente.
- Datos obligatorios vacíos.
- Estados no permitidos.
- Intento de eliminar la cuenta administrativa activa.
- Confirmación antes de eliminar en la interfaz.

### Preguntas probables

- ¿Dónde se controla realmente la seguridad?
- ¿Qué mensaje recibe un usuario ante un error?
- ¿Cómo evitan registros huérfanos?
- ¿Qué ocurre si se intenta crear una evidencia para una verificación inexistente?
- ¿La interfaz por sí solo puede proteger la aplicación?

### Respuesta clave

«La interfaz mejora la experiencia, pero el servidor es la autoridad. Las relaciones se validan en la API y la base mantiene claves foráneas. Los errores se traducen a mensajes generales en español, sin enviar trazas técnicas al usuario».

---

## Criterio 5 — Roles, permisos y código organizado

**Responsable:** Suns.

### Qué debe explicar Suns

- Diferencia entre visitante, Usuario y Administrador.
- Qué puede hacer cada rol.
- Cómo se registra un Usuario.
- Cómo se provisiona el Administrador.
- Cómo el JWT identifica la sesión.
- Cómo el servidor verifica el rol.
- Qué menús aparecen en la interfaz según el rol.
- Por qué ocultar un botón no es suficiente.
- Cómo se separan servicios, componentes, rutas, modelos, esquemas y pruebas.

### Tabla de permisos que debe memorizar

| Acción | Visitante | Usuario | Administrador |
|---|---:|---:|---:|
| Ver noticias publicadas | Sí | Sí | Sí |
| Registrarse | Sí | Ya tiene cuenta | No aplica |
| Crear noticia | No | Sí | Según flujo autorizado |
| Revisar cola editorial | No | No | Sí |
| Publicar/rechazar noticia | No | No | Sí |
| CRUD de categorías | No | No | Sí |
| CRUD de reportes | No | No | Sí |
| CRUD de verificaciones | No | No | Sí |
| CRUD de evidencias | No | No | Sí |
| Cambiar rol de usuario | No | No | Sí |

### Preguntas probables

- ¿Por qué no se puede escoger Administrador al registrarse?
- ¿Dónde se comprueba el rol: React o FastAPI?
- ¿Qué pasa si alguien llama directamente la API?
- ¿Cómo protegen la contraseña?
- ¿Qué ocurre si un Administrador intenta eliminarse?

---

## Criterio 6 — IoT/Móvil, si aplica

**Responsable:** Monroy.

### Explicación recomendada

Este criterio es condicional. EchoSena, en la versión presentada, es una **aplicación web adaptable**. No se debe inventar un componente IoT o una aplicación móvil nativa que no exista.

Monroy debe explicar:

- Que la interfaz web puede ser consultada desde un navegador de escritorio o pantalla pequeña.
- Que no se declaró un alcance de sensores, dispositivos IoT ni aplicación móvil nativa.
- Que la pertinencia debe confirmarse con el instructor o jurado.
- Que, si el criterio no aplica por tratarse de una solución web, la justificación debe quedar explícita.
- Que construir un subsistema IoT/móvil nuevo sin requisito aprobado alteraría el alcance y no sería una respuesta responsable para esta entrega.

### Preguntas probables

- ¿Por qué no hicieron una aplicación móvil?
- ¿La interfaz adaptable equivale a una aplicación móvil?
- ¿Dónde está el dispositivo IoT?
- ¿Qué cambiaría si el proyecto tuviera ese requisito?

### Respuesta segura

«El alcance aprobado de esta entrega es web. La interfaz es adaptable, pero no la presentamos como aplicación móvil nativa ni como sistema IoT. Si el criterio se considera obligatorio, necesitamos la confirmación del instructor y un alcance adicional aprobado».

---

## Criterio 7 — Despliegue accesible fuera de local y configuración por ambiente

**Responsable:** Willyam.

### Qué debe explicar Willyam

- Diferencia entre ejecutar en `localhost` y desplegar en una URL accesible desde otra red/dispositivo.
- Qué componentes deben desplegarse: interfaz, servidor y base de datos.
- Qué variables cambian por ambiente: URL de API, host/puerto de DB, usuario, contraseña, secreto JWT, directorio multimedia y configuración CORS si aplica.
- Por qué `.env.example` puede compartirse pero `.env` no.
- Cómo probar comprobación de disponibilidad, inicio de sesión y catálogo desde fuera del host.
- Por qué los secretos deben estar en variables protegidas del proveedor.
- Qué significa tener una reversa y cómo evitar perder datos.

### Estado honesto

La versión interna fue ejecutada en sandbox y navegador; el despliegue público fuera de local debe validarse en el equipo o proveedor que se use para la sustentación. No se debe afirmar que existe una URL pública estable si no está disponible en el momento de la exposición.

### Preguntas probables

- ¿Dónde está la URL pública?
- ¿Cómo separarían desarrollo, demo y producción?
- ¿Qué sucede con el archivo multimedia al reiniciar?
- ¿Cómo cambiarían las credenciales sin modificar el código?
- ¿Cómo revertirían una versión defectuosa?

---

## Criterio 8 — Manual técnico y manual de usuario con capturas

**Responsable:** Suns.

### Qué debe explicar Monroy

Este es uno de los criterios más sencillos porque se apoya en documentos concretos. Debe mostrar que la documentación se puede seguir y que coincide con la versión presentada.

Debe conocer:

- `README.md`: visión general, arquitectura, pruebas y estado.
- `MANUAL_ARRANQUE_SUPER_DETALLADO.md`: Docker y ruta sin Docker.
- `CHECKLIST_ENTREGA_FINAL.md`: comprobaciones antes de la demo.
- `GUIA_SUSTENTACION_FINAL.md`: recorrido funcional.
- `PRUEBAS_E2E_BACKUP.md`: pruebas, respaldo y restauración.
- `REGLAS_NEGOCIO_VERSION_INTERNA.md`: reglas del comportamiento.
- Capturas del inicio de sesión, catálogo, Centro de gestión, Categorías y Reportes.

### Qué debe demostrar

1. Que una persona nueva sabe qué instalar.
2. Que conoce dónde crear `.env`.
3. Que puede levantar Docker o la instalación nativa.
4. Que sabe crear el Administrador temporalmente.
5. Que puede verificar `/health`, `/docs` y la interfaz.
6. Que puede ejecutar pruebas.
7. Que sabe qué hacer si falla MySQL, un puerto o el inicio de sesión.
8. Que el manual no promete funciones que la versión no tiene.

### Preguntas probables

- ¿Qué documento usaría alguien que nunca ha ejecutado el proyecto?
- ¿Qué diferencia hay entre el manual técnico y el manual de usuario?
- ¿Dónde están las capturas reales?
- ¿Qué datos son ficticios?
- ¿Cómo se protege la contraseña del Administrador?

---

## Criterio 9 — Respaldos y migración de datos

**Responsable:** Monroy.

### Qué debe explicar Willyam

- Qué datos se respaldan: la base de datos y, por separado, archivos multimedia si existen.
- Que `database/backup.sh` genera un SQL y su checksum SHA-256.
- Que el respaldo debe guardarse en una ubicación controlada y no solo en el servidor.
- Que `database/restore.sh` exige `CONFIRM_RESTORE=SI_RESTAURAR_ECHOSENA` porque la restauración reemplaza datos.
- Que antes de restaurar se debe verificar el checksum y realizar un respaldo del estado actual.
- Que después de restaurar se comprueban tablas, conteos, relaciones, suite servidor y prueba E2E rápida.
- Que una migración manual debe probarse primero sobre un clon desechable y en el orden documentado.
- Que la retención, cifrado y almacenamiento externo son decisiones de operación que deben definirse para producción.

### Comandos que debe conocer

```bash
export MYSQL_PASSWORD='...'
./database/respaldo.sh ./backups

CONFIRM_restauración=SI_RESTAURAR_ECHOSENA \
  ./database/restauración.sh ./backups/echosena_YYYYMMDD_HHMMSS.sql
```

### Preguntas probables

- ¿Por qué usar checksum?
- ¿Por qué la restauración pide confirmación?
- ¿El respaldo incluye imágenes y videos?
- ¿Qué probarían después de restaurar?
- ¿Qué diferencia hay entre respaldo y migración?

### Respuesta clave

«El SQL respalda los datos relacionales; los archivos multimedia requieren respaldo separado. El checksum comprueba integridad del archivo y la variable de confirmación evita restauraciones accidentales. Después se repiten las pruebas».

---

## Criterio 10 — Plan de QA, métricas y análisis estático

**Responsable:** Willyam.

### Qué debe explicar Suns

- Diferencia entre prueba manual, prueba automatizada, compilación, compileall y prueba E2E rápida.
- Qué se mide: pruebas aprobadas/total, compilación, compilación, comprobación de disponibilidad, inicio de sesión, CRUD, errores, integridad del respaldo y resultado de restauración.
- Qué significa que una advertencia no bloqueante no sea lo mismo que un error.
- Qué criterios de aceptación se usan para una noticia, un reporte, una verificación, una evidencia y un usuario.
- Que no se debe afirmar cero defectos sin haber ejecutado la verificación correspondiente.
- Que la interfaz no usa Vitest por decisión de alcance; se valida por compilación y recorrido funcional.
- Qué herramientas podrían incorporarse para análisis estático si el jurado lo exige: Ruff para Python y ESLint para JavaScript, registrando versión y salida.

### Evidencias actuales

- `backend/tests/` con 28 pruebas aprobadas.
- `python -m compileall` aprobado.
- `npm run build` aprobado.
- `backend/tests/e2e_smoke.py` aprobado.
- Lista de comprobación y documentación de resultados.

### Preguntas probables

- ¿Qué diferencia hay entre una prueba unitaria y la prueba E2E rápida?
- ¿Por qué no hicieron Vitest?
- ¿Qué significa 28 passed?
- ¿Qué cubre y qué no cubre SQLite?
- ¿Cómo detectarían un problema de estilo o seguridad estática?

---

## Criterio 11 — Informe final de verificación de calidad

**Responsable:** Suns.

### Qué debe explicar Willyam

Debe presentar el informe como una comparación entre evidencia y requisito, no como una lista de afirmaciones.

Para cada punto debe indicar:

- Qué se esperaba.
- Qué se ejecutó.
- En qué ambiente se ejecutó.
- Qué resultado se obtuvo.
- Qué defecto se encontró y cómo se corrigió.
- Qué advertencia existe.
- Qué sigue pendiente.
- Qué archivo, log, captura o comando respalda la afirmación.

### Resultados que debe memorizar

- 28 pruebas servidor aprobadas.
- Compilación de la interfaz aprobada.
- Compileall aprobado.
- Prueba E2E rápida por HTTP aprobado.
- Recorrido de navegador con Usuario y Administrador realizado.
- Centro de gestión reorganizado y probado.
- Advertencia Starlette/httpx no bloqueante.
- Docker/MySQL del equipo y despliegue público sujetos a validación del entorno de entrega.

### Preguntas probables

- ¿Cómo saben que la prueba se ejecutó realmente?
- ¿Qué diferencia hay entre evidencia histórica y evidencia de esta versión?
- ¿Qué defectos no fueron corregidos?
- ¿Qué significaría declarar un criterio parcial?
- ¿Qué resultado no deberían presentar como validado?

---

## Criterio 12 — Explicación individual y reflexión de cuatro trimestres

**Responsable:** Monroy.

### Regla de participación

Este criterio no debe quedar asignado a una sola persona. Cada integrante debe hablar de:

- Qué aportó técnicamente o documentalmente.
- Qué aprendió sobre interfaz, servidor, base de datos, pruebas y despliegue.
- Qué dificultad enfrentó.
- Qué decisión tomó el equipo.
- Qué quedó pendiente.
- Qué cambiaría en el siguiente ciclo.

### Reflexión sin inventar

Si no existe una bitácora exacta de cada trimestre, se debe hablar de aprendizajes y evolución verificable, no inventar fechas, reuniones o tareas. Pueden organizar la reflexión así:

- **T1:** comprensión del problema, requisitos, modelos y maquetas.
- **T2:** organización del proyecto, arquitectura, base de datos y primeras rutas.
- **T3:** integración funcional, autenticación, roles, noticias y medios.
- **T4:** pruebas, errores, CRUD administrativos, documentación, respaldo y preparación de sustentación.

Cada persona debe dar un ejemplo concreto y verificable de una contribución propia.

### Preguntas probables

- ¿Qué hizo específicamente cada integrante?
- ¿Qué error importante encontraron?
- ¿Qué aprendieron del trabajo en equipo?
- ¿Qué harían diferente?
- ¿Qué parte del sistema entiende mejor cada uno?

---

# 4. Orden recomendado para exponer

## Apertura — los tres

1. Saludo y presentación del equipo.
2. Explicación de la problemática.
3. Objetivo de EchoSena.
4. Aclaración del alcance: versión interna funcional y demostrable.
5. Indicación de que todos conocen el sistema completo.

## Bloque 1 — Producto y arquitectura — Suns

1. Mostrar catálogo público.
2. Explicar interfaz, servidor y base de datos.
3. Presentar el criterio 3.
4. Explicar el flujo de noticia pendiente a publicada.

## Bloque 2 — Roles y errores — Suns

1. Iniciar sesión como Usuario.
2. Registrar o mostrar cuenta Usuario.
3. Crear noticia.
4. Explicar criterios 5 y 10.
5. Mostrar validaciones y mensajes generales.

## Bloque 3 — Implantación y datos — Willyam

1. Explicar el plan de implantación.
2. Mostrar estructura de archivos y configuración.
3. Explicar errores, integridad y permisos.
4. Explicar respaldo, restauración y migraciones.
5. Presentar criterios 2, 4, 7, 9 y 11.

## Bloque 4 — Administración — Suns y Willyam

1. Iniciar sesión como Administrador.
2. Abrir Cola de revisión.
3. Publicar o rechazar una noticia pendiente.
4. Abrir Centro de gestión.
5. Mostrar Resumen.
6. Entrar a Categorías.
7. Entrar a Reportes.
8. Entrar a Verificaciones.
9. Entrar a Usuarios.
10. Entrar a Evidencias.
11. Mostrar que solo se visualiza el módulo seleccionado.

## Bloque 5 — Documentación y criterio condicional — Monroy

1. Mostrar `MANUAL_ARRANQUE_SUPER_DETALLADO.md`.
2. Mostrar `GUIA_SUSTENTACION_FINAL.md`.
3. Mostrar capturas reales del inicio de sesión y Centro de gestión.
4. Explicar el criterio 6: alcance web, no IoT/móvil nativo.
5. Presentar criterio 8: manual técnico y manual de usuario.

## Bloque 6 — Calidad y resultados — Willyam

1. Ejecutar o mostrar los resultados de Pytest.
2. Mostrar compileall.
3. Mostrar compilación interfaz.
4. Mostrar prueba E2E rápida.
5. Explicar la advertencia Starlette/httpx.
6. Presentar criterio 11.

## Cierre — los tres

1. Cada integrante expresa su aporte y aprendizaje.
2. Responder preguntas cruzadas.
3. Declarar claramente pendientes de infraestructura/producción.
4. Mostrar el ZIP final y la documentación.
5. Agradecer y quedar atentos a preguntas.

---

# 5. Preguntas cruzadas que deben ensayar

Cada integrante debe ser capaz de contestar estas preguntas:

1. ¿Qué pasa si un Usuario intenta publicar una noticia directamente por la API?
2. ¿Por qué el Administrador no se crea desde el registro público?
3. ¿Por qué una noticia pendiente no aparece en el catálogo?
4. ¿Dónde se valida que exista la categoría?
5. ¿Qué diferencia hay entre `PENDIENTE`, `PUBLICADO` y `RECHAZADO`?
6. ¿Qué ocurre si se elimina una categoría asociada a una noticia?
7. ¿Qué contiene un respaldo y qué no contiene?
8. ¿Qué se debe hacer después de restaurar?
9. ¿Qué cubren las 28 pruebas?
10. ¿Qué no demuestra una prueba con SQLite?
11. ¿Qué diferencia hay entre `npm run build` y una prueba de usuario?
12. ¿Qué diferencia hay entre un prueba E2E rápida HTTP y una prueba E2E de navegador?
13. ¿Dónde están los secretos?
14. ¿Qué pasa si expira el JWT?
15. ¿Cómo se protege la cuenta del Administrador activo?
16. ¿Qué falta para hablar de producción?
17. ¿Por qué no hay Vitest?
18. ¿Por qué no hay IoT o aplicación móvil nativa?
19. ¿Cómo repetirían la instalación desde cero?
20. ¿Qué hicieron personalmente durante el proyecto?

---

# 6. Lista final para el ensayo

Antes de la sustentación, los tres deben comprobar:

- [ ] Pueden explicar el objetivo y alcance sin leer.
- [ ] Pueden dibujar la arquitectura.
- [ ] Pueden ubicar `App.jsx`, `api.js`, `main.py`, rutas, pruebas, schema, carga inicial y scripts de respaldo.
- [ ] Pueden explicar Usuario y Administrador.
- [ ] Pueden ejecutar o explicar el inicio de sesión.
- [ ] Pueden crear una noticia y mostrar su estado pendiente.
- [ ] Pueden publicar o rechazar desde la cola editorial.
- [ ] Pueden navegar por los seis módulos administrativos.
- [ ] Pueden explicar los 28 pruebas y la prueba E2E rápida.
- [ ] Pueden explicar respaldo, restauración y migraciones.
- [ ] Pueden diferenciar lo validado de lo pendiente.
- [ ] Pueden responder preguntas cruzadas.
- [ ] Tienen preparada una reflexión honesta de T1, T2, T3 y T4.
- [ ] Saben dónde está el ZIP final y el checksum.
- [ ] No exponen contraseñas reales ni archivos `.env`.

## Mensaje final que debe quedar claro

> EchoSena es una versión interna funcional y demostrable. El flujo de Usuario y Administrador está implementado, el servidor tiene pruebas, la interfaz compila, existe un prueba E2E rápida, el panel administrativo está organizado por módulos y la documentación permite repetir el arranque. Los pendientes de Docker en el equipo, despliegue público, almacenamiento durable y endurecimiento de producción están identificados y no se presentan como funcionalidades ya demostradas.
