# Alcance diferido y decisiones futuras — EchoSena

**Versión:** paquete v5, derivado del ZIP v4, de planificación ADSO T4
**Fecha:** 22 de noviembre de 2026  
**Base de decisiones:** índice `DOCUMENTOS_Y_VIGENCIA.md` y reglas/requisitos recibidos.

## Cómo interpretar los diferimientos

Este apartado separa decisiones de dominio todavía ambiguas y trabajo no imprescindible de la checklist. Diferir no significa borrar un requisito, cambiar una regla unilateralmente ni declarar aprobado un criterio. La lista de 12 criterios sigue siendo el objetivo de cierre del 26 de noviembre. Si uno no se demuestra a tiempo, se registra como pendiente; el jurado puede no aprobar.

Antes de aceptar un diferimiento que cambie alcance, el líder debe obtener confirmación del instructor/equipo dueño del requisito. Mantener el estado actual y anotar impacto mientras la decisión no exista. No ampliar el modelo de datos o las reglas de negocio en el último momento para “llenar” un documento.

## Ampliación multimedia incorporada a v5 y límite operativo

La carga real de imágenes y videos para noticias, portada única basada en imagen y selección obligatoria de una categoría existente se incorporan al alcance de v5; ya no se tratan como trabajo futuro de código. Los límites de formato y tamaño indicados en `IMPLEMENTACION_MULTIMEDIA_Y_FUNCIONAMIENTO_INTERFACES.md` son decisiones técnicas provisionales, no requisitos confirmados por el usuario/instructor; deben revisarse antes de producción.

El almacenamiento inicial de archivos en el filesystem del servidor permite una demostración técnica, pero por sí solo no garantiza persistencia después de reiniciar, respaldo/restauración, alta disponibilidad ni acceso durable en hosting. Provisionar almacenamiento persistente, cuotas, copias de seguridad, retención y monitoreo es trabajo operativo futuro; su costo no está cotizado y no se debe activar un servicio pago sin autorización.

## Decisiones de dominio para una fase futura, salvo aprobación expresa

1. **Rol Verificador.** La regla RN-02 actual enumera Usuario y Administrador. No crear el tercer rol sin requisitos, permisos y esquema aprobados. Para la demostración de T4, evidenciar los roles actualmente aprobados y pedir confirmación sobre la discrepancia.
2. **Significado y visibilidad de `REPORTADO`.** No inventar quién puede cambiarlo ni si se ve públicamente. Dejar una decisión registrada para análisis futuro; probar los estados implementados según la fuente vigente.
3. **Política definitiva de borrado en cascada e historial.** No cambiar `ON DELETE`/relaciones ni borrar datos reales. Para el checklist, probar integridad de la BD de demostración con las restricciones vigentes; documentar el comportamiento actual y pedir aprobación de la política definitiva.
4. **Varias verificaciones por noticia.** No imponer unicidad, historial o múltiples registros nuevos sin decisión. Documentar el comportamiento actual y preparar propuesta posterior.
5. **Reportes anónimos.** Mantener el requisito y comportamiento vigente de identidad autenticada; no habilitar anonimato por decisión de último minuto. Llevar la pregunta al responsable del producto.
6. **Normalización general de estados (`PUBLICADA`/`PUBLICADO`) y etiquetas.** No renombrar esquema/datos/código de forma transversal antes del cierre. La implementación consultada usa `PUBLICADO` para lectura pública; registrar la discrepancia y proponer su resolución después.
7. **IoT/móvil.** El criterio dice “si aplica”. Pedir respuesta al instructor. Solo si confirma que no está en el alcance web se adjunta justificación y se marca ➖. Si confirma que sí aplica, no se considera diferido ni cumplido: el equipo debe mostrar integración funcional y justificarla.
8. **NoSQL, dominio propio, escalamiento y funciones no aprobadas.** No introducir otra base ni pagar dominio/infraestructura empresarial si no están en el alcance de EchoSena o la rúbrica. Usar MySQL relacional según el proyecto y un entorno de demo válido, si está disponible sin costo adicional.

## No se deben etiquetar como “futuro” si se pretende cumplir la checklist

Estos puntos están nombrados directamente por la evaluación. No se excluyen por falta de tiempo; deben intentarse, probarse y documentarse antes de decidir su estado:

- integración completa frontend/API/MySQL y ausencia de errores críticos en los flujos demostrados;
- manejo de errores e integridad referencial verificadas;
- permisos conectados entre interfaz y backend;
- despliegue público con configuración por ambiente;
- manual técnico y manual de usuario con capturas reales;
- backup/restauración documentados y migración probada cuando aplique;
- plan de QA con estándares, métricas y análisis estático realmente ejecutado;
- informe final de verificación con defectos resueltos y pendientes;
- backlog final/porcentaje, retrospectiva T1–T4 y plan de implantación;
- explicación del sistema por cada integrante.

Si cualquiera no se alcanza para el jueves 26, el informe final debe registrarlo como no cumplido o parcial, explicar la causa real, adjuntar evidencia del intento y describir trabajo futuro. No cambiarlo a “cumplido” solo por haber escrito este plan.

## Registro mínimo de cada diferimiento

Para cada punto futuro, completar durante la planeación o sustentación: identificador, texto de requisito/regla, decisión pendiente, responsable de aprobar, impacto funcional/técnico, riesgo, trabajo temporal permitido, fecha o condición de revisión y confirmación del instructor. La retrospectiva y las razones de no logro deben ser las del grupo; no crear testimonios en nombre de integrantes.
