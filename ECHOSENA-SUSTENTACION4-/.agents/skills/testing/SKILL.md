---
name: testing
description: "Planificación, ejecución segura y reporte de pruebas para EchoSena. Usar al revisar cobertura, crear pruebas o comprobar cambios de frontend, backend, API o base de datos."
---

# Pruebas de EchoSena

## Alcance permitido

Limita esta habilidad a los archivos de pruebas, datos ficticios de prueba y configuración exclusiva de pruebas que existan en el proyecto o cuya creación haya sido autorizada. Puede incluir pruebas automatizadas de frontend y backend, pruebas de integración o extremo a extremo y sus fixtures, según las herramientas realmente presentes.

Antes de modificar, inspecciona la estructura y los comandos ya configurados. Identifica las rutas exactas y el efecto de cada prueba. No inventes herramientas, cobertura existente ni resultados.

## Límites

- No cambies código de producto para hacer que una prueba pase; informa el defecto y propone el cambio para el skill de categoría correspondiente.
- No alteres modelos, esquema, migraciones o datos reales; coordina el código de base de datos con `database-mysql`.
- No cambies lógica de API, interfaz o despliegue; deriva las propuestas a `backend-fastapi`, `frontend-react` o `deployment`.
- No ejecutes pruebas que borren, migren o modifiquen datos, contacten servicios externos, cambien cuentas o alteren ambientes compartidos sin autorización específica.
- No instales herramientas o dependencias ni cambies configuraciones generales del proyecto sin explicar y recibir autorización.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto. Explica cualquier cambio a archivos de pruebas y espera autorización explícita antes de editar.
2. Inspecciona los scripts y herramientas existentes; confirma el comando y qué recursos podría modificar antes de ejecutarlo.
3. Elige comprobaciones acordes con el cambio: unitarias, integración, API, interfaz o extremo a extremo, solo si existen y son seguras para el ambiente autorizado.
4. Usa datos ficticios o aislados. Si la prueba puede modificar archivos, datos, servicios o cuentas, detente y pide permiso específico.
5. Ejecuta únicamente las comprobaciones autorizadas o las que no alteren datos ni archivos del proyecto. No ejecutes todo el conjunto si incluye operaciones de efecto desconocido.
6. Informa el comando exacto, ambiente, resultado observado, errores y limitaciones. Separa pruebas con SQLite, pruebas reales con MySQL, compilación, navegador y despliegue; una no demuestra las demás.

## Reporte de cobertura y defectos

Relaciona los casos con los requisitos o cambios revisados. Distingue pruebas aprobadas, fallidas, omitidas y no ejecutadas. Registra los defectos reproducibles con pasos y evidencia no sensible; no declares el proyecto libre de errores basándote en una cantidad limitada de pruebas.