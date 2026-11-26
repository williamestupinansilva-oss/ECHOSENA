# Plan de cierre ADSO T4 — EchoSena

**Corte de planificación:** domingo 22 de noviembre de 2026  
**Fecha de entrega:** jueves 26 de noviembre de 2026  
**Base de código de esta derivación:** ZIP v4 `ECHOSENA-main-corregido-v4-plan-cierre.zip`, SHA-256 `048525bed090218edb292193640b40b447f16da1fcde4eeabfb7e11e4f2b0f2e`. El paquete v5 agrega carga real de medios, portada por noticia y selección obligatoria de categoría; no modifica v3/v4.  
**Presupuesto de caja objetivo:** COP 100.000 exactos  
**Estado:** plan propuesto; no es evidencia de que las tareas ya se hayan ejecutado ni garantía de aprobación.

## Propósito y reglas

El equipo debe preparar evidencia para los 12 renglones de la checklist. No se propone retirar criterios. El único renglón condicional es IoT/móvil: confirmar con el instructor si aplica al alcance web de EchoSena y guardar su respuesta. Si aplica, se necesita una integración demostrable; si no aplica, justificarlo expresamente.

Los requisitos ambiguos de dominio se detallan en `ALCANCE_DIFERIDO_PARA_FUTURO.md`. Diferir una decisión de negocio no equivale a cumplir un criterio técnico. En particular, no se pueden dar por demostrados MySQL, la integración del frontend, el despliegue, respaldos, análisis estático ni el conocimiento de cada integrante sin evidencia real. La carga de imágenes/videos es una ampliación pedida para v5, no reemplaza ni excluye ninguno de los 12 criterios.

## Presupuesto de caja

- **COP 50.000 — objetivo propuesto para una sesión técnica 1 de 60 minutos, aún por cotizar/confirmar:** despliegue de demostración fuera de local, configuración segura por ambiente y conexión de API a MySQL.
- **COP 50.000 — objetivo propuesto para una sesión técnica 2 de 60 minutos, aún por cotizar/confirmar:** revisión de roles integrados, categorías/portada, pruebas de carga y acceso a medios, ensayo de migración/backup/restore y repaso de la demostración técnica.
- **COP 0 — software, dominio, hosting y material impreso:** usar únicamente herramientas disponibles y un plan gratuito si permite llegar a una URL pública sin tarjeta ni cargos. Railway publica una alternativa Free a USD 0 con créditos y límites, y un trial de USD 5 por 30 días; en Free la comparación no incluye bases gestionadas, por lo que no debe suponerse un MySQL gestionado gratuito. MySQL tendría que ejecutarse como servicio propio/container y comprobarse antes de depender de él. Si se exige pagar, detener esa alternativa y pedir acceso de prueba institucional; no activar cobros. [1]
- **Total presupuestado: COP 100.000.** Exigir confirmación escrita del total antes de reservar y que incluya todos los cargos. Perfiles públicos en Colombia muestran tutoría de programación alrededor de COP 50.000/h, pero eso no es cotización, disponibilidad ni garantía de experiencia en FastAPI/MySQL; seleccionar solo a alguien que confirme ese stack y el total fijo. [2] [3]

No se ha contratado asesoría ni efectuado pago. La implementación, documentos y sustentación corresponden al grupo y no se contabilizan como desembolso. Si no se obtiene un precio cerrado de COP 100.000, no usar una tarifa abierta; no es posible prometer gasto exacto sin aceptar una cotización fija.

La función multimedia se implementa en el código de esta derivación sin una compra de servicio de medios: costo incremental de caja planificado **COP 0**, sujeto a confirmar que las dos sesiones técnicas se mantienen en COP 100.000 total. Esto no es cotización de mano de obra ni cubre hosting o almacenamiento persistente; el costo de producción para conservar archivos no está cotizado. No habilitar planes pagos ni introducir cargos automáticos.

## Responsables funcionales

Asignar nombres y disponibilidad real el 22 de noviembre. Una persona puede cubrir más de una función, pero todos participan en la sustentación.

- **Gestión y requisitos:** backlog, porcentaje reproducible, retrospectiva T1–T4 y plan de implantación.
- **Backend y datos:** API, MySQL, errores, integridad referencial, migración y autorización server-side.
- **Frontend:** login, autorización visual por rol, consumo de API y prueba desde navegador.
- **QA/despliegue/documentación:** ambientes, hosting, pruebas, análisis estático, manuales, capturas y backup/restore.
- **Todos:** revisión de evidencias, demostración del sistema completo y reflexión de equipo.
- **Asesor técnico (COP 100.000 total):** acompaña dos sesiones prácticas; no sustituye al grupo ni certifica trabajo no observado.

## Calendario del 22 al 26 de noviembre

### Domingo 22 — inicio y reparto

1. Abrir tablero con los 12 criterios: responsable, subtareas, fecha, evidencia de cierre y estado real.
2. Hacer copia aislada del ZIP v4; crear rama/área de trabajo y usar datos sintéticos. Congelar cambios de dominio ambiguos salvo decisión aprobada.
3. Gestión inventaría historias/tareas reales del backlog y calcula porcentaje como `elementos completados / total de elementos incluidos × 100`; define en el mismo documento qué cuenta como elemento. No calcularlo a partir de una impresión general.
4. Cada integrante aporta recuerdos y evidencias reales para la retrospectiva T1, T2, T3 y T4. Gestión consolida sin atribuir experiencias que no ocurrieron.
5. Preparar para lunes cuenta, variables de ejemplo, `database/schema.sql`, plan de demo, credenciales de prueba no reutilizadas y un diagrama simple de arquitectura.

### Lunes 23 — integración, MySQL y despliegue

1. Antes de la asesoría, preparar el entorno local y la plataforma de demostración; no subir secretos al repositorio.
2. En la sesión técnica 1, desplegar frontend/API y MySQL o una instancia MySQL de prueba accesible; separar variables locales y de demostración.
3. Crear una base vacía a partir de `database/schema.sql` y demostrar lectura y escritura desde la interfaz a través de API y MySQL. Probar una noticia con categoría, imagen de portada y video, y anotar por separado dónde quedan los bytes y si ese almacenamiento persiste al reiniciar el entorno.
4. Ejecutar los flujos críticos y guardar URL, hora, navegador, resultados y capturas sin contraseñas; no presentar la carga local como evidencia de almacenamiento durable de producción.
5. Si no hay conexión MySQL, tratarlo como bloqueo crítico. No marcar D2/D3 como cumplidos mientras no exista prueba.

### Martes 24 — roles, errores, integridad y recuperación

1. Integrar login del backend al frontend. Mostrar las acciones correspondientes a Usuario/Administrador; comprobar que la API rechaza operaciones no autorizadas aunque se manipule la interfaz. Verificar que el Usuario elija una categoría existente y que la portada sea una imagen única, con selección explícita o asignación por defecto de la primera imagen.
2. Probar validaciones, errores 401/403/404/422/500 relevantes, duplicados, relaciones/llaves foráneas y transacciones con datos sintéticos. Registrar cada caso y resultado.
3. En base desechable, probar todas las migraciones del proyecto, incluida la de medios de noticias; crear backup y restaurarlo, comprobando integridad antes/después. No aplicar migraciones en datos reales.
4. Pedir la confirmación escrita del instructor sobre D2* IoT/móvil y guardar la respuesta.
5. En la sesión técnica 2, pedir al asesor que revise el flujo completo, el mayor bloqueo y la recuperación. El equipo opera y explica; no recibir como “prueba” una captura preparada sin ejecutar el flujo.

### Miércoles 25 — QA y documentos de entrega

1. Ejecutar la suite vigente (línea base v4: 11 tests), `python -m compileall -q app tests` y `npm run build`. Añadir pruebas para tipos/tamaños, permisos, portada/categoría y servicio de medios; adjuntar conteo y salidas reales, sin atribuirlas a MySQL si corren con SQLite.
2. Configurar y ejecutar herramientas de análisis estático/lint compatibles (por ejemplo Ruff para Python y ESLint para JavaScript). Guardar configuración, versión y salida; no afirmar que se configuraron si no corrieron.
3. Definir métricas verificables: pruebas aprobadas/total, errores críticos abiertos/cerrados, resultado de lint, build, conexión MySQL y restauración.
4. Terminar el plan de implantación: secuencia, responsable nominal, criterio de éxito y reversa.
5. Terminar manual técnico y manual de usuario con capturas reales del sistema desplegado; finalizar la estrategia backup/restore/migración.
6. Elaborar el informe final de verificación, lista de defectos y razones honestas de todo elemento no alcanzado. Gestión cierra backlog y retrospectiva T1–T4.

### Jueves 26 — ensayo y sustentación

1. Congelar cambios y respaldar el estado que se va a presentar.
2. Ejecutar la demo desde otro equipo o red: URL pública, login, permisos, operación MySQL y manejo de al menos un error esperado.
3. Mostrar la restauración del respaldo o su registro verificable; presentar los manuales, QA y plan de implantación.
4. Cada integrante explica el sistema completo: propósito, arquitectura, datos, roles, pruebas, despliegue y limitaciones.
5. Completar el instrumento con el estado que respalde la evidencia. El jurado conserva la calificación y decisión; no marcar “cumple” por intención o por este plan.

## Condiciones de control

- La secuencia ordena actividades, pero no excluye criterios de la checklist.
- No implementar a última hora roles o estados ambiguos sin aprobación; mantener la referencia vigente y documentar la decisión pendiente.
- No usar credenciales reales, datos personales, screenshots de un sistema que no está funcionando ni pruebas que no se ejecutaron.
- El plan gratuito puede dormir, tener cuotas o no incluir MySQL gestionado. Revalidarlo el día 23; si no permite demo, solicitar infraestructura institucional. Un plan gratis no se debe presentar como disponibilidad de producción.
- Si un criterio sigue incompleto el 26, consignar evidencia, bloqueo y trabajo futuro; esto es transparente, pero el jurado puede no considerarlo suficiente para aprobar.

## Referencias de precios consultadas

[1]: https://railway.com/pricing "Railway pricing"
[2]: https://www.superprof.co/clases/python/colombia/ "Clases de Python en Colombia"
[3]: https://www.superprof.co/clases/programacion/colombia/ "Clases de programación en Colombia"
