---
name: frontend-react
description: "Desarrollo y mantenimiento de la interfaz EchoSena con React y Vite. Usar al analizar o proponer cambios en páginas, componentes, navegación, estilos y comunicación del frontend con la API."
---

# Frontend React de EchoSena

## Alcance permitido

Limita esta habilidad al código y estilos del frontend dentro de `frontend/`, especialmente páginas, componentes, navegación, formularios, estado visual y cliente que consume la API, siempre que esas rutas y convenciones existan realmente.

Inspecciona primero el proyecto para conocer su estructura, librerías y patrones. Antes de proponer cambios, identifica los archivos concretos y explica qué verá o podrá hacer la persona usuaria después del cambio.

## Límites

- No cambies endpoints, validaciones del servidor, servicios ni lógica de backend; coordina esas necesidades con `backend-fastapi`.
- No cambies tablas, relaciones, consultas ni migraciones; coordina con `database-mysql`.
- No cambies configuración de despliegue o ambientes; coordina con `deployment`.
- No añadas ni actualices dependencias, herramientas de construcción o configuración de Vite sin incluirlas expresamente en la propuesta y recibir autorización.
- No modifiques pruebas; corresponde a `testing`.
- No trates controles visuales como sustituto de la autorización del servidor. No inventes roles, pantallas, opciones o reglas del producto.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto. Explica lo que pretendes cambiar y espera autorización explícita antes de editar.
2. Revisa requisitos vigentes, componentes existentes y la forma actual de llamar a la API. Distingue hechos observados de supuestos.
3. Propón cambios limitados al frontend y señala impactos en contrato API, permisos, datos o archivos multimedia. Si otro ámbito necesita cambios, enuméralo como dependencia y pide autorización separada.
4. Considera estados de carga, éxito, error y vacío; validación apropiada para la experiencia de usuario, claridad de mensajes, teclado, lectores de pantalla y diferentes tamaños de pantalla cuando correspondan.
5. Tras autorización, modifica solo las rutas aprobadas. No amplíes alcance a cambios de backend, datos, configuración o dependencias sin permiso.
6. Ejecuta únicamente comprobaciones autorizadas o que no alteren datos ni archivos. Informa si se ejecutó compilación, pruebas o verificación en navegador; no las confundas entre sí.

## Integración con la API

Respeta el contrato comprobado del backend. Si se requiere cambiar la forma de una solicitud o respuesta, documenta esa dependencia y detente antes de editar el backend. No muestres como disponible una acción que el servidor no permita o no implemente.