---
name: deployment
description: "Preparación y configuración autorizada de ambientes para desplegar EchoSena. Usar al revisar archivos de despliegue, variables de entorno, contenedores, automatización de entrega, respaldos o reversión."
---

# Despliegue de EchoSena

## Alcance permitido

Limita esta habilidad a los archivos y procedimientos de configuración de ambientes y despliegue que existan en el proyecto o cuya creación se haya autorizado. Pueden incluir, si están presentes, definiciones de contenedores, configuración del proveedor de hosting, scripts operativos, configuración de integración y entrega, y plantillas de variables de entorno sin valores secretos.

Primero identifica la estructura existente, los ambientes disponibles y los archivos concretos implicados. No des por hecho que EchoSena ya está desplegado ni que utiliza un proveedor, contenedor o flujo de publicación particular.

## Límites

- No despliegues, publiques, reinicies servicios, cambies DNS, modifiques recursos externos ni ejecutes acciones en producción sin autorización específica que identifique el servicio y la operación.
- No guardes, imprimas ni compartas contraseñas, tokens, claves privadas ni valores secretos. Usa nombres de variables o valores ficticios en ejemplos.
- No cambies lógica de frontend/backend, modelos de base de datos ni datos; deriva esas necesidades a `frontend-react`, `backend-fastapi` o `database-mysql`.
- No instales dependencias ni cambies versiones de herramientas sin explicar el impacto y recibir autorización.
- No afirmes que un sistema fue desplegado o está accesible si no existe evidencia de la operación y su resultado.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto; explica los cambios y espera autorización explícita antes de editar.
2. Revisa las configuraciones existentes sin revelar secretos. Separa lo comprobado de cualquier requisito supuesto.
3. Propón solo cambios de despliegue y ambientes. Enumera rutas exactas, ambientes afectados, valores que deberá proporcionar el usuario, riesgos, costos conocidos y estrategia de reversión.
4. Distingue preparar archivos de configuración, compilar, probar localmente, desplegar y verificar disponibilidad; son pasos diferentes.
5. Tras autorización, cambia únicamente los archivos aprobados. Pide autorización adicional para publicar o alterar un servicio externo aunque ya se haya autorizado editar una configuración.
6. Comprueba solo lo autorizado y seguro. No ejecutes comandos que puedan borrar datos, reemplazar archivos, alterar servicios o exponer información sin autorización expresa.

## Seguridad operativa

Mantén separados desarrollo, pruebas y producción cuando el proyecto lo permita. Documenta requisitos de respaldo y recuperación antes de operaciones con riesgo de pérdida de datos. Informa qué quedó configurado, qué se ejecutó, en qué ambiente y qué permanece pendiente; no registres credenciales.