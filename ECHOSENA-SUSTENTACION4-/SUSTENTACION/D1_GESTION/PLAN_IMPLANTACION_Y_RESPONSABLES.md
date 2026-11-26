# D1 — Plan de implantación, responsables y criterios de éxito

| Paso | Actividad | Responsable principal | Apoyo | Criterio de éxito |
|---:|---|---|---|---|
| 1 | Obtener/descomprimir proyecto y verificar raíz | Monroy | Todos | Existen servidor, interfaz, database y Compose |
| 2 | Elegir Docker o instalación nativa | Suns | Willyam | No se mezclan rutas ni puertos |
| 3 | Configurar `.env` sin compartir secretos | Willyam | Suns | Servidor puede leer configuración con contraseña oculta |
| 4 | Crear esquema y cargar carga inicial demo | Willyam | Monroy | Tablas y conteos visibles |
| 5 | Levantar API y interfaz | Suns | Willyam | Disponibilidad, `/docs` y la interfaz responde |
| 6 | Crear Administrador temporal | Willyam | Monroy | Inicio de sesión del administrador funciona sin guardar contraseña en código |
| 7 | Ejecutar suite, compileall y compilación | Suns | Todos | 28 pruebas, compileall y compilación aprobados |
| 8 | Ejecutar prueba E2E rápida HTTP | Suns | Willyam | Comprobación de disponibilidad, inicio de sesión y CRUD E2E pasan |
| 9 | Ejecutar recorrido navegador | Monroy | Todos | Usuario crea noticia; El Administrador revisa/publica |
| 10 | Realizar respaldo/restauración de ensayo | Willyam | Monroy | SQL, checksum, restauración y conteos verificados |
| 11 | Registrar evidencia y reversa | Monroy | Todos | Capturas/logs fechados y procedimiento repetible |

## Reversa

- Si el cambio es de código: conservar ZIP anterior, detener servicios y volver a la versión validada.
- Si el cambio es de base: hacer respaldo antes de migrar; probar sobre clon; restaurar ante fallo.
- No ejecutar `docker compose down -v` en datos que se quieran conservar.
