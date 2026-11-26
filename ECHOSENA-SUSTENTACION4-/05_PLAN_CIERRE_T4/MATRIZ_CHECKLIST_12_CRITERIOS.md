# Matriz de cierre — checklist ADSO T4

**Proyecto:** EchoSena  
**Estado base:** versión v3, revisada el 22 de noviembre de 2026.  
**Advertencia:** esta matriz registra qué se encontró y qué falta; no declara cumplidas las acciones futuras. Los estados iniciales son: ✅ evidencia suficiente, 🟡 parcial/incompleto, 🔴 no demostrado, ➖ condicional/no aplica sujeto a confirmación.

La base fue `ECHOSENA-main-corregido-v3-PDF.zip`, SHA-256 `94265291a537ce82ed83e4a33d524b36953e772b123f47901f26dea80cba331c`. La evaluación completa inicial está en el informe externo `EVALUACION_CHECKLIST_ADSO_T4_ECHOSENA_V3.md`. En v3 pasaron 11 pruebas Pytest con SQLite, `compileall` y build Vite; MySQL real, despliegue público y flujo de roles en frontend no estaban probados.

## D1 — Gestión

### 1. Backlog final, porcentaje, justificación y retrospectiva T1–T4

**Estado base:** 🔴 No demostrado.  
**Falta:** backlog final medible y retrospectiva de los cuatro trimestres.  
**Acción antes del 26:** Gestión crea una lista de tareas a partir del alcance/requisitos vigentes; fija el denominador y estados; calcula porcentaje sin estimación subjetiva; añade razones del trabajo no alcanzado. Cada integrante aporta hechos, fechas aproximadas o artefactos reales de cada trimestre.  
**Responsable:** gestión + todos los integrantes.  
**Cierre/evidencia:** documento firmado/validado por el grupo con porcentaje reproducible, razones y retrospectiva T1/T2/T3/T4. No inventar historias retrospectivas.

### 2. Plan de implantación con secuencia, responsables y éxito

**Estado base:** 🔴 No demostrado.  
**Falta:** plan formal y asignaciones.  
**Acción antes del 25:** describir preparación, despliegue, configuración por ambiente, base de datos, smoke test, respaldo y reversa; poner nombres, dependencias, tiempos y criterios de aceptación por paso.  
**Responsable:** líder de implantación + backend/DB + QA.  
**Cierre/evidencia:** plan ejecutable con URL/ambiente objetivo y criterios que otra persona pueda comprobar.

## D2 — Artefactos técnicos

### 3. Sistema integrado frontend + backend + base relacional/NoSQL

**Estado base:** 🟡 Parcial: React/Vite compila, FastAPI tiene 11 tests con SQLite; no hay prueba de MySQL real o E2E.  
**Falta:** demostrar operación completa sin errores críticos contra la BD de destino.  
**Acción días 23–24:** desplegar frontend/API y MySQL de prueba; crear esquema; ejecutar login/lectura/escritura de datos sintéticos desde el navegador; comprobar reinicio/persistencia. MySQL relacional es la base prevista, no hace falta añadir NoSQL sin requisito aprobado.  
**Responsable:** backend/DB + frontend + asesor en sesión 1.  
**Cierre/evidencia:** URL accesible, cadena navegador→API→MySQL demostrada, consultas/filas comprobadas, logs con secretos ocultos y checklist de flujos sin errores críticos.

### 4. Errores robustos e integridad referencial

**Estado base:** 🟡 Parcial: hay validaciones y esquema; no se verificó MySQL ni todos los CRUD/errores.  
**Falta:** validar fallos por capa, relaciones, transacciones y comportamiento ante datos inválidos.  
**Acción días 24–25:** probar entrada inválida, no autenticado, no autorizado, no encontrado, duplicado y error de BD; inspeccionar FKs y huérfanos; probar operaciones que cambian varias tablas; validar borrados conforme a reglas aprobadas. No inventar política de cascadas.  
**Responsable:** backend/DB + QA.  
**Cierre/evidencia:** resultados de pruebas reproducibles, consultas de integridad sin huérfanos, defectos clasificados y regla de borrado aprobada o identificada como bloqueo.

### 5. Roles/permisos en frontend/backend y código organizado

**Estado base:** 🟡 Parcial: backend aplica Usuario/Administrador; el README dice que React no tiene login ni administración.  
**Falta:** integración visual de login/roles y demostración coherente con autorizaciones backend. El registro público fuerza Usuario y el procedimiento para aprovisionar la primera cuenta Administrador debe definirse de forma segura y aprobada.  
**Acción días 24–25:** conectar formulario de login con el endpoint existente; mostrar menús/acciones por rol; acordar y ejecutar un procedimiento controlado para una cuenta Administrador de prueba (no habilitar privilegios por autorregistro); probar una cuenta de Usuario y una de Administrador; verificar 401/403 al llamar directamente endpoints; no confiar solo en ocultar botones. Revisar estructura, secretos y nombres antes del ZIP.  
**Responsable:** frontend + backend + QA.  
**Cierre/evidencia:** demo de ambos roles, pruebas de permisos del servidor y revisión estructural.

### 6. IoT/Móvil — “si aplica”

**Estado base:** ➖ condicional: el paquete es web y no declara alcance móvil/IoT.  
**Falta:** decisión explícita sobre aplicabilidad.  
**Acción el 23:** pedir al instructor confirmación por escrito. Si responde que no aplica, adjuntar justificación técnica de alcance web. Si responde que sí aplica, acordar de inmediato la demostración mínima integrada y técnicamente justificable; el plan y presupuesto actual no reservan tiempo para construir un subsistema nuevo.  
**Responsable:** líder + instructor + integrante técnico asignado.  
**Cierre/evidencia:** respuesta del instructor y, si es aplicable, prueba funcional observada. No marcar N/A sin validación.

## D3 — Implantación y despliegue

### 7. Despliegue accesible fuera de local y configuración por ambiente

**Estado base:** 🔴 No demostrado.  
**Falta:** URL pública y separación comprobable de configuraciones.  
**Acción día 23:** desplegar demo por URL pública; definir variables locales y de demo por separado; almacenar secretos en el proveedor, con `.env.example` sin claves; ensayar desde un dispositivo/red diferente.  
**Responsable:** QA/despliegue + backend/frontend; asesor en sesión 1.  
**Cierre/evidencia:** URL/fecha, variables documentadas sin valores sensibles, smoke test desde fuera del host local y procedimiento de reversa. Si el host gratuito falla, pedir ambiente institucional en vez de incurrir en gasto adicional.

### 8. Manual técnico y manual de usuario con capturas reales

**Estado base:** 🟡 Parcial: README da instrucciones locales; no se encontraron manual de usuario ni capturas reales.  
**Falta:** los dos manuales separados y validados contra la instalación que se presenta.  
**Acción día 25:** documentar requisitos, preparación de base, variables, instalación, ejecución, despliegue, acceso, roles y solución de fallos. Capturar del sistema real login, vista de Usuario, vista de Administrador y un flujo principal; no editar capturas para aparentar estados que no existen.  
**Responsable:** documentación + frontend + QA.  
**Cierre/evidencia:** manual técnico reproducible y manual de usuario ilustrado con fecha/versión.

### 9. Backups y migración de datos

**Estado base:** 🟡 Parcial: hay migración SQL manual; no se aplicó y no hay estrategia/restauración probada.  
**Falta:** procedimiento de respaldo, retención, custodia, restauración y proceso seguro de migración.  
**Acción día 24:** documentar qué se respalda, responsable, frecuencia/retención, cómo cifrar/guardar fuera del servidor y restaurar; ejecutar backup y restore de una base sintética; probar migración sobre clon desechable antes/después y conservar resultados.  
**Responsable:** backend/DB + QA; asesor en sesión 2.  
**Cierre/evidencia:** archivo sintético de backup, log de restore y verificación de conteos/relaciones; pasos de migración y reversa. Nunca usar una BD real para un ensayo.

## D4 — Documentación y calidad

### 10. Plan de QA, métricas y análisis estático

**Estado base:** 🔴 No demostrado como plan; existen pruebas pero no se encontró estándar/métrica/herramienta estática configurada.  
**Falta:** plan formal que defina qué se prueba, cómo se mide y qué herramientas corren.  
**Acción día 25:** definir criterios de aceptación; configurar Ruff para Python y ESLint para JavaScript si el árbol lo permite; ejecutar y guardar versión/salida; medir tests aprobados/total, build, defectos severos abiertos/cerrados, integridad y restore.  
**Responsable:** QA + backend/frontend.  
**Cierre/evidencia:** documento de QA, config versionada, logs de herramientas y tabla de métricas. No afirmar cero defectos si no se inspeccionaron.

### 11. Informe final de verificación de calidad

**Estado base:** 🟡 Parcial: existe informe v3 con 11 tests y límites; no contiene aún verificación de MySQL/despliegue del nuevo plan.  
**Falta:** resultados finales, defectos corregidos/pendientes y justificación por evidencia.  
**Acción día 25:** generar el informe tras correr QA; relacionar cada test con resultado y ambiente; listar defecto, severidad, impacto, responsable, corrección o razón de diferimiento; mencionar advertencias y limitaciones.  
**Responsable:** QA + líder.  
**Cierre/evidencia:** informe versionado y reproducible; solo decir “aprobado” si hay log/captura verificable.

## D5 — Trabajo en equipo y proceso

### 12. Explicación individual y reflexión de cuatro trimestres

**Estado base:** 🔴 No demostrable desde archivos; no hay evidencia de sustentación individual.  
**Falta:** que cada integrante pueda explicar el sistema completo y participar en la reflexión T1–T4.  
**Acción días 22–26:** cada integrante prepara un guion de arquitectura, flujo principal, base, permisos, pruebas, despliegue y limitaciones; los demás hacen preguntas cruzadas. Consolidar retrospectiva con aportes de todo el equipo.  
**Responsable:** todos.  
**Cierre/evidencia:** ensayo observado con lista de integrantes/temas cubiertos y reflexión validada. La sustentación real la determina el jurado.

## Cierre de la matriz

Los estados descritos son la línea base de v3, no el resultado final de v4. Al llegar al 26, reemplazar cada estado con el resultado observado y adjuntar artefactos. Si un criterio no se completa, indicarlo como pendiente con causa y trabajo futuro; el plan no convierte una intención en cumplimiento.

## Actualización de evidencia v5 — 22 de noviembre de 2026

Esta actualización no sustituye la revisión completa de cada criterio ni declara aprobado el checklist. Se limita a resultados de la copia v5 derivados del ZIP v4:

| Criterio | Evidencia/estado observado en v5 | Sigue pendiente |
|---|---|---|
| 1 | Sin evidencia nueva del backlog final, porcentaje reproducible o retrospectiva T1–T4. | Aporte real del equipo y validación de Gestión. |
| 2 | El plan de cierre existe como planificación. | Asignar personas nominales, ejecutar y validar secuencia/éxito/reversa. |
| 3 | Parcial: build y 17 pruebas SQLite aprobados; smoke local frontend→Vite proxy→FastAPI→MySQL 8.0.46 aprobado; lecturas de noticias/categorías respondieron 200 (base vacía). | E2E interactivo y flujo de escritura/auth; base destino, categorías aprobadas, persistencia y ausencia de errores críticos en integración completa. |
| 4 | Parcial: esquema nuevo aplicado en MySQL 8.0.46 sandbox; pruebas de validación/permisos/portada/borrado con SQLite; migración revisada como aditiva. | Migración sobre base existente, integridad/errores en todos los módulos, backup/restore y CRUD restante. |
| 5 | Parcial: UI de Usuario/Administrador construida; controles backend de medios probados; alta pública sigue forzando rol Usuario. | Prueba E2E de ambos roles, aprovisionamiento Admin controlado y revisión integral de permisos. |
| 6 | Condicional/no resuelto. | Respuesta expresa del instructor sobre IoT/móvil. |
| 7 | Sin evidencia nueva de despliegue. | URL accesible fuera del entorno local y variables por ambiente verificadas. |
| 8 | Parcial: README y documento de interfaces/costo describen instalación y uso de la función multimedia. | Manuales técnico/usuario completos con capturas reales del sistema ejecutándose. |
| 9 | Parcial: migración aditiva incluida e inspeccionada estáticamente. | Ejecutar migración, backup y restore en entorno desechable; definir retención y almacenamiento de archivos duradero. |
| 10 | Parcial: conteos de pruebas, `compileall` y build registrados. | Plan QA formal, estándares/métricas y herramienta de análisis estático configurada y ejecutada. |
| 11 | Parcial: resultados y límites de pruebas v5 registrados en `VALIDACION_Y_PENDIENTES.md`. | Informe final de la entrega tras pruebas MySQL/despliegue y defectos restantes. |
| 12 | Sin evidencia nueva de explicación individual/reflexión del equipo. | Ensayo observado y reflexión auténtica de los cuatro trimestres. |

Resultados v5 reproducidos en sandbox: **17 pruebas Pytest aprobadas** usando SQLite (una advertencia deprecada Starlette/httpx), `python -m compileall -q app tests` aprobado y `npm run build` aprobado con Vite 7.3.6. Prueba integrada adicional: MySQL 8.0.46 local, `schema.sql` aplicado y GET de noticias/categorías vía proxy Vite→API respondió 200 con listas vacías. No se probó despliegue, almacenamiento persistente, E2E interactivo ni ejecución de la migración sobre una base existente. El presupuesto COP 100.000 sigue siendo una propuesta no contratada; el costo incremental de código/demo local es COP 0 y el costo de hosting/almacenamiento durable no está cotizado.
