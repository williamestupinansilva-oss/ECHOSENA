---
name: database-mysql
description: "Análisis y cambios autorizados del modelo de datos de EchoSena con SQLAlchemy y MySQL. Usar para tablas, relaciones, restricciones, consultas, scripts de esquema y migraciones."
---

# Base de datos MySQL de EchoSena

## Alcance permitido

Limita esta habilidad al diseño y acceso a datos: modelos SQLAlchemy, definición de tablas y relaciones, restricciones e índices, consultas específicas de base de datos, scripts SQL de esquema y migraciones, solo cuando dichos elementos existan o su creación haya sido autorizada.

Inspecciona primero la estructura real del proyecto, el motor configurado y los documentos vigentes. Antes de editar, identifica cada ruta exacta y explica el efecto esperado sobre el esquema o los datos. Distingue una propuesta de migración de una migración realmente ejecutada.

## Límites y protección de datos

- No edites rutas FastAPI, servicios o lógica de negocio ajena al acceso a datos; coordina esos cambios con `backend-fastapi`.
- No edites la interfaz React/Vite, configuración de despliegue ni pruebas; coordina cada necesidad con el skill correspondiente.
- No ejecutes `DROP`, borrados masivos, reinicios, migraciones ni comandos que alteren una base de datos existente sin explicar el impacto y obtener autorización específica para esa operación.
- No uses datos reales en pruebas ni guardes credenciales, contraseñas o cadenas de conexión en archivos o salidas.
- No asumas que una prueba con SQLite demuestra compatibilidad con MySQL, ni que el proyecto usa una herramienta de migraciones determinada antes de comprobarlo.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto. Explica el cambio propuesto y espera autorización explícita antes de editar o ejecutar operaciones que alteren datos.
2. Examina modelos, configuración visible sin secretos, esquema existente y relaciones relevantes. Registra qué está confirmado y qué falta verificar.
3. Evalúa claves primarias y foráneas, nulabilidad, unicidad, integridad referencial, índices y comportamiento transaccional según el requisito.
4. Enumera archivos, comandos y ambientes afectados. Si el cambio repercute en endpoints, interfaz o despliegue, indícalo, pero no modifiques esos ámbitos sin autorización.
5. Tras autorización, limita la edición a los archivos aprobados. No apliques migraciones ni cambies datos salvo que la autorización incluya expresamente la operación, el ambiente y el alcance.
6. Reporta las comprobaciones de forma precisa: inspección estática, prueba con SQLite, prueba real con MySQL u operación de migración son evidencias distintas.

## Registro de resultados

Informa el motor y ambiente efectivamente usados, comandos ejecutados, resultado observado, errores y limitaciones. No afirmes que la estructura está íntegra o que MySQL funciona si no se verificó con evidencia adecuada.