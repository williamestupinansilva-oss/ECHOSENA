-- Agrega almacenamiento de metadatos para imágenes y videos de noticias.
-- Las filas y archivos de imagenes_noticia existentes no se alteran.
CREATE TABLE IF NOT EXISTS medios_noticia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT NOT NULL,
    tipo VARCHAR(10) NOT NULL,
    es_portada TINYINT(1) NOT NULL DEFAULT 0,
    nombre_archivo VARCHAR(255) NOT NULL,
    archivo_guardado VARCHAR(80) NOT NULL UNIQUE,
    tipo_mime VARCHAR(100) NOT NULL,
    tamano INT NOT NULL,
    fecha_subida TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX ix_medios_noticia_noticia_id (noticia_id),
    CONSTRAINT fk_medios_noticia_noticia
        FOREIGN KEY (noticia_id)
        REFERENCES noticias(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
