# D1 — Backlog final, porcentaje y retrospectiva

**Proyecto:** EchoSena
**Versión evaluada:** entrega interna funcional
**Fecha:** 25 de noviembre de 2026

## Método de cálculo

El porcentaje se calcula con una escala reproducible para los 12 criterios de la checklist:

- **1.00 — Completo para la entrega interna:** existe implementación/documentación y evidencia verificable.
- **0.75 — Avance alto/parcial:** el flujo interno está validado, pero queda una comprobación de infraestructura, producción o formalización.
- **0.50 — Parcial:** existe implementación o documentación importante, pero falta una verificación relevante.
- **0.25 — Inicial:** existe preparación, pero la evidencia principal aún depende del ensayo o aporte del equipo.
- **0.00 — Pendiente:** no existe evidencia suficiente.

**Fórmula:** `(suma de puntuaciones de los 12 criterios / 12) × 100`.

## Resultado actual

**Suma:** 9.00 de 12.

**Avance reproducible:** **75%**.

Este porcentaje no significa que el 25% restante sea código faltante. Principalmente representa validaciones de despliegue externo, formalización de QA, decisión sobre IoT/móvil y ensayo/reflexión del equipo.

## Backlog por criterio

| # | Criterio | Estado | Puntaje | Evidencia actual | Pendiente concreto | Responsable de sustentación |
|---:|---|---|---:|---|---|---|
| 1 | Backlog, porcentaje y retrospectiva T1–T4 | Parcial alto | 0.75 | Este backlog y la documentación del proyecto | Validar aportes y retrospectiva real de cada integrante | Willyam |
| 2 | Plan de implantación | Completo interno | 1.00 | `MANUAL_ARRANQUE_SUPER_DETALLADO.md` y plan de implantación | Repetir en el equipo de entrega | Suns |
| 3 | Interfaz + servidor + base relacional | Parcial alto | 0.75 | React/Vite, FastAPI, SQLAlchemy, carga inicial, recorrido y prueba E2E rápida | Validar MySQL/Docker del equipo y persistencia tras reinicio | Monroy |
| 4 | Errores e integridad referencial | Completo interno | 1.00 | Handlers globales, reglas, 28 pruebas y relaciones | Ampliar comprobación sobre MySQL objetivo | Willyam |
| 5 | Roles, permisos y organización | Completo interno | 1.00 | JWT, Usuario/Administrador, CRUD protegido y recorrido | Repetir prueba directa 401/403 en entorno de entrega | Suns |
| 6 | IoT/Móvil, si aplica | Condicional | 0.50 | Aplicación web adaptable y justificación de alcance | Obtener confirmación del instructor sobre N/A | Monroy |
| 7 | Despliegue fuera de local | Parcial | 0.50 | Dockerfiles, Compose y manual de ambientes | Tener URL accesible desde otra red y reversa | Willyam |
| 8 | Manual técnico y de usuario | Parcial alto | 0.75 | README, manual detallado, guía y capturas reales | Separar/validar manual de usuario con capturas finales | Suns |
| 9 | Respaldos y migración | Parcial alto | 0.75 | `backup.sh`, `restore.sh`, scripts SQL y documentación | Ejecutar restauración sobre una instancia desechable del equipo | Monroy |
| 10 | Plan QA, métricas y análisis estático | Parcial alto | 0.75 | 28 pruebas, compileall, compilación, E2E y checklist | Ejecutar herramienta estática si el jurado la solicita | Willyam |
| 11 | Informe final de calidad | Completo interno | 1.00 | `VALIDACION_Y_PENDIENTES.md`, checklist y bitácoras | Anexar logs/capturas de la sesión final | Suns |
| 12 | Explicación individual y reflexión T1–T4 | Inicial | 0.25 | `ORDEN_DE_LA_SUSTENTACION.md` y guion | Realizar ensayo observado y completar aportes reales | Monroy + todos |

## Prioridad inmediata antes de exponer

1. Cada integrante completa su aporte real de T1–T4; no se inventan fechas ni tareas.
2. Ensayar el recorrido de Usuario y Administrador al menos una vez por integrante.
3. Confirmar si el criterio 6 se declara no aplicable por alcance web.
4. Validar Docker/MySQL y, si es posible, respaldo/restauración en la máquina de sustentación.
5. Guardar capturas y logs finales en las carpetas D2, D3 y D4.

## Retrospectiva por trimestre

| Trimestre | Qué debe completar el equipo | Evidencia aceptable |
|---|---|---|
| T1 | Problema, requisitos, análisis y alcance inicial | Requisitos, modelos, maquetas o documentos originales |
| T2 | Arquitectura, base, rutas y primeras integraciones | Esquema, estructura de código y decisiones técnicas |
| T3 | Autenticación, roles, noticias, medios y CRUD | Código, pruebas y recorrido funcional |
| T4 | Correcciones, pruebas, documentación y preparación | Logs, checklist, E2E, capturas, ZIP y ensayo |

Cada integrante debe añadir un párrafo con su contribución real, aprendizaje, dificultad y mejora propuesta.
