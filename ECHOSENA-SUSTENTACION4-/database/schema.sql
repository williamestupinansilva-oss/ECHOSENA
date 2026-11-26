# Crear la base de datos
CREATE DATABASE IF NOT EXISTS echosena_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

# Seleccionar la base de datos
USE echosena_db;


# Tabla de usuarios
# Almacena los usuarios registrados que pueden publicar, comentar o administrar contenido
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    rol ENUM('Usuario', 'Administrador') NOT NULL DEFAULT 'Usuario',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


# Tabla de categorías
# Almacena las categorías utilizadas para clasificar las noticias
CREATE TABLE categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255)
);


# Tabla de noticias
# Almacena las publicaciones realizadas en el portal
CREATE TABLE noticias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    categoria_id INT NOT NULL,
    titulo VARCHAR(200) NOT NULL,
    contenido TEXT NOT NULL,
    estado ENUM('PENDIENTE', 'PUBLICADO', 'RECHAZADO', 'REPORTADO') NOT NULL DEFAULT 'PENDIENTE',
    motivo_rechazo TEXT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_publicacion TIMESTAMP NULL,

    CONSTRAINT fk_noticia_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_noticia_categoria
        FOREIGN KEY (categoria_id)
        REFERENCES categorias(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);


# Tabla de imágenes de las noticias
# Permite almacenar una o varias imágenes asociadas a una noticia
CREATE TABLE imagenes_noticia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT NOT NULL,
    nombre_archivo VARCHAR(255) NOT NULL,
    ruta_archivo VARCHAR(500) NOT NULL,
    tipo_mime VARCHAR(100) NOT NULL,
    tamano INT NOT NULL,
    fecha_subida TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_imagen_noticia
        FOREIGN KEY (noticia_id)
        REFERENCES noticias(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


# Tabla de imágenes y videos nuevos asociados a noticias
CREATE TABLE medios_noticia (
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


# Tabla de comentarios
# Almacena los comentarios realizados por los usuarios en las noticias
CREATE TABLE comentarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT NOT NULL,
    usuario_id INT NOT NULL,
    contenido TEXT NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_comentario_noticia
        FOREIGN KEY (noticia_id)
        REFERENCES noticias(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_comentario_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


# Tabla de reportes
# Registra los reportes realizados sobre noticias publicadas
CREATE TABLE reportes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT NOT NULL,
    usuario_id INT NULL,
    motivo TEXT NOT NULL,
    estado ENUM('Pendiente', 'Aceptado', 'Rechazado') NOT NULL DEFAULT 'Pendiente',
    fecha_reporte TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_reporte_noticia
        FOREIGN KEY (noticia_id)
        REFERENCES noticias(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_reporte_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);


# Tabla de verificaciones
# Registra el resultado de la revisión realizada sobre una noticia reportada
CREATE TABLE verificaciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT NOT NULL,
    usuario_id INT NOT NULL,
    estado ENUM('PENDIENTE', 'VERIFICADA', 'FALSA', 'RECTIFICADA') NOT NULL DEFAULT 'PENDIENTE',
    observaciones TEXT,
    fecha_verificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_verificacion_noticia
        FOREIGN KEY (noticia_id)
        REFERENCES noticias(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_verificacion_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


# Tabla de evidencias
# Almacena las evidencias utilizadas durante la verificación de una noticia
CREATE TABLE evidencias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    verificacion_id INT NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    url VARCHAR(500),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_evidencia_verificacion
        FOREIGN KEY (verificacion_id)
        REFERENCES verificaciones(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
