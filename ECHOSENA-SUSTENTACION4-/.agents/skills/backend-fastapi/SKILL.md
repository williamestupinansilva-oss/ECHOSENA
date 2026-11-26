---
name: backend-fastapi
description: "Desarrollo y mantenimiento de la API y lógica del servidor EchoSena con FastAPI y SQLAlchemy. Usar al analizar o proponer cambios en rutas, endpoints, esquemas de entrada/salida y servicios del backend."
---

# Backend FastAPI de EchoSena

## Alcance permitido

Limita el trabajo de esta habilidad al código Python del backend que implemente la API y su lógica, en particular rutas o endpoints FastAPI, esquemas de validación de solicitudes y respuestas, servicios y la conexión entre esas capas, siempre que existan en la estructura real del proyecto.

Antes de proponer archivos concretos, inspecciona la organización existente y sigue sus patrones. Nombra cada archivo que pretendas modificar y explica si cambia el contrato de una API (sus rutas, datos de entrada o respuesta). Considera que esos cambios pueden afectar al frontend y pide autorización para ese alcance relacionado.

## Límites

- No modifiques modelos de datos, tablas, relaciones, migraciones ni scripts de esquema; pertenecen al alcance de `database-mysql`.
- No modifiques código, estilos, navegación ni configuración de React/Vite; pertenecen a `frontend-react`.
- No modifiques pruebas ni su configuración; pertenecen a `testing`.
- No cambies autenticación, autorización, validación de archivos ni controles de seguridad sin tratarlo como trabajo de `security` y declarar los archivos exactos.
- No cambies configuración de ambientes, despliegue, dependencias ni secretos con esta habilidad.
- No supongas que existen capas, carpetas, paquetes, endpoints o funciones que no hayas comprobado.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto antes de analizar o actuar. Respeta la obligación de explicar el cambio y esperar autorización explícita.
2. Revisa requisitos vigentes, código y convenciones existentes; separa hechos observados de supuestos.
3. Traza el recorrido de la solicitud: endpoint, validación, lógica y respuesta. Conserva compatibilidad salvo que el cambio de contrato haya sido aprobado.
4. Propón cambios solo en el alcance de esta habilidad. Enumera rutas exactas, efectos sobre otros componentes, riesgos y comprobaciones previstas.
5. Tras autorización, modifica únicamente los archivos aprobados. No amplíes el alcance si aparece una necesidad relacionada; detente y consulta.
6. Ejecuta únicamente comprobaciones autorizadas o que no alteren datos ni archivos del proyecto. Informa comandos y resultados reales, incluidos errores.

## Calidad y seguridad

Valida las entradas en el servidor, devuelve errores coherentes con el patrón existente y evita filtrar información interna en las respuestas. No incluyas secretos en el código ni en registros. No declares que el backend está integrado o funciona con MySQL basándote solo en la compilación, pruebas con SQLite o inspección de código; especifica exactamente qué se comprobó.