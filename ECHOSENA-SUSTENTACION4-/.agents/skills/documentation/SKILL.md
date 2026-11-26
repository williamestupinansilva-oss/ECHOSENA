---
name: documentation
description: "Documentación de EchoSena como bitácora detallada y en Markdown o PDF. Usar al crear, editar, revisar o convertir manuales, informes, planes, actas, matrices o evidencia del proyecto."
---

# Documentación de EchoSena

## Propósito y alcance

Crear y mantener documentación clara, verificable y útil para continuar el proyecto. Documentar el trabajo como una bitácora cronológica y detallada, sin convertir suposiciones o planes en resultados ya realizados.

Usar esta habilidad al redactar o modificar manuales, informes, planes, matrices de checklist, registros de decisiones, evidencia de pruebas o cualquier otro documento de EchoSena.

## Formatos permitidos

- Crear documentación del proyecto únicamente en Markdown (`.md`) o PDF (`.pdf`). No crear documentos de proyecto en `.txt`, Word (`.doc`/`.docx`), hojas de cálculo (`.xls`/`.xlsx`), HTML, presentaciones u otros formatos documentales.
- Preferir Markdown como versión editable y fuente principal. Usar PDF cuando se necesite una versión final para compartir, imprimir o entregar.
- Si se entregan Markdown y PDF del mismo documento, comprobar que ambos contienen la misma información y que el PDF se generó desde la versión actual del Markdown.
- La regla de formatos se aplica a la documentación, no a los archivos propios del programa, como código, SQL, JSON, configuración, imágenes o datos. No cambies el formato de fuentes existentes ni conviertas o elimines archivos recibidos sin autorización.
- Si el usuario pide expresamente un formato documental distinto de Markdown o PDF, explica la regla y solicita orientación antes de producirlo.

## Bitácora obligatoria

Registrar el trabajo de forma cronológica, detallada y comprensible para una persona que no estuvo presente. Mantener las entradas anteriores: no borrar ni reescribir silenciosamente la historia. Corregir una entrada previa mediante una nota o una nueva entrada fechada que explique la corrección.

Para cada actividad significativa, incluir cuando la información exista:

1. **Fecha y hora:** usar la hora local indicada por el usuario o el entorno; identificar la zona horaria si se conoce. No inventar una fecha.
2. **Versión y entorno:** indicar versión del proyecto y si el trabajo se hizo en local, sandbox, pruebas, MySQL, SQLite, navegador o despliegue, según corresponda.
3. **Objetivo:** explicar qué necesidad se atendió y a qué parte del proyecto o criterio de aceptación se relaciona.
4. **Trabajo realizado:** describir las acciones concretas en orden; nombrar las rutas de archivos o componentes afectados y resumir qué cambió. Distinguir cambios hechos de recomendaciones no ejecutadas.
5. **Decisiones y autorización:** registrar las decisiones confirmadas que afecten el trabajo y el alcance autorizado. No atribuir decisiones al usuario, instructor o equipo si no están confirmadas.
6. **Comprobaciones y evidencia:** anotar comandos o procedimientos relevantes, resultado observado, errores o advertencias y ubicación de la evidencia. No afirmar una prueba exitosa si no se ejecutó.
7. **Estado y límites:** marcar el resultado como completado, parcial, pendiente o fallido; explicar qué no se comprobó y por qué.
8. **Pendientes y siguiente paso:** enumerar tareas restantes y asignar responsable o fecha solo cuando estén acordados.
9. **Costo:** registrar cifras únicamente cuando estén verificadas; diferenciar costo real, estimación, propuesta y servicio no cotizado.

Usar títulos, listas, tablas o bloques de código cuando faciliten la consulta. Añadir enlaces Markdown relativos a los documentos y archivos de evidencia pertinentes. Explicar los términos técnicos poco comunes la primera vez que se usen.

## Reglas de exactitud y seguridad

- Separar claramente hechos observados, decisiones aprobadas, propuestas, supuestos y tareas futuras.
- Diferenciar implementación en código, compilación, pruebas automatizadas con SQLite, prueba con MySQL, prueba interactiva en navegador y despliegue. Una no demuestra automáticamente las otras.
- Relacionar la documentación con la versión correcta del proyecto y mantener coherentes README, bitácora, checklist e informes cuando una actualización autorizada los afecte.
- No declarar cumplido un criterio del checklist solo porque exista un plan o documento; indicar la evidencia concreta y los pendientes.
- No incluir contraseñas, tokens, claves privadas, datos personales innecesarios ni secretos en Markdown, PDF, capturas o ejemplos. Ocultar o reemplazar valores sensibles antes de registrar salidas.
- No inventar autores, responsables, fechas, costos, resultados, aprobaciones, capturas ni decisiones. Si un dato no está disponible, marcarlo como desconocido o pendiente.
- No reemplazar documentos o registros existentes sin seguir `.AGENTS.md`: explicar primero los cambios y esperar autorización expresa.

## Plantilla sugerida para una entrada de bitácora

```markdown
## AAAA-MM-DD — Título breve de la actividad

- **Versión / entorno:**
- **Responsable:** solo si está confirmado.
- **Objetivo:**
- **Autorización / decisión relacionada:**
- **Trabajo realizado:**
- **Archivos o componentes afectados:**
- **Comprobaciones y resultados:**
- **Estado:** completado / parcial / pendiente / fallido.
- **Limitaciones o riesgos:**
- **Pendientes / siguiente paso:**
- **Costo:** valor verificado, estimación o “no cotizado”.
- **Evidencia:** enlaces Markdown a archivos permitidos (`.md` o `.pdf`) y a resultados pertinentes.
```