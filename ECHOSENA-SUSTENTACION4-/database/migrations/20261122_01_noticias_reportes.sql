-- Migración manual para bases ya creadas.
-- No ejecutar automáticamente ni en producción sin respaldo y revisión.
-- Ejecutar una sola vez: confirmar primero que noticias.motivo_rechazo no exista.

ALTER TABLE noticias
    ADD COLUMN motivo_rechazo TEXT NULL AFTER estado;

-- Alinea el valor por defecto con los valores permitidos por el ENUM existente.
ALTER TABLE reportes
    ALTER COLUMN estado SET DEFAULT 'Pendiente';
