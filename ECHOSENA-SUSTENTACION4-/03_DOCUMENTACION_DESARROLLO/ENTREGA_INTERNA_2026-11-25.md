# Entrega interna de EchoSena

Se implementó una versión interna demostrable sobre una copia del proyecto original.

## Cambios

- Manejadores globales de errores FastAPI: validaciones, permisos, rutas inexistentes y errores inesperados devuelven mensajes en español sin detalles técnicos.
- Cliente HTTP React con traducción de estados HTTP y fallos de red a mensajes entendibles.
- Panel interno de administración con resumen de usuarios, reportes, verificaciones y evidencias.
- Seed ficticio ampliado y documentado; los correos utilizan el dominio reservado `example.com`.
- Se conservaron los controles de autorización en backend.

## Cuenta administrativa de demo

La cuenta de demostración no se imprime en la interfaz ni se agrega como secreto del proyecto. El procedimiento de ejecución interno crea una cuenta temporal en la base aislada y la credencial se entrega únicamente durante la verificación de la sesión.

## Límites

El almacenamiento multimedia local es válido para la demo, no para producción. No se desplegó públicamente ni se utilizó una base real. El rol Verificador independiente y la semántica definitiva de REPORTADO siguen fuera del alcance.

## Actualización final de interfaz y validación — 25 de noviembre de 2026

El Centro de gestión fue reorganizado visualmente. Ahora cuenta con navegación por **Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias**. El Resumen concentra métricas y accesos; cada CRUD se muestra solo cuando se selecciona su módulo.

La validación final registró 28 pruebas backend aprobadas, compilación Python aprobada, build frontend aprobado y smoke E2E HTTP aprobado. También se realizó un recorrido interactivo en navegador con registro/login de Usuario, creación de noticia, revisión/publicación por Administrador y navegación por Categorías y Reportes.

