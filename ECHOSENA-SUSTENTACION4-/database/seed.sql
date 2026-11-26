-- SEED DE DEMOSTRACION INTERNA. Todos los datos son ficticios.
-- Los correos usan .invalid y no representan personas, instituciones ni hechos reales.
-- El seed no contiene credenciales de Administrador; el administrador temporal se crea
-- durante la ejecución aislada mediante una variable de entorno efímera.
START TRANSACTION;

INSERT INTO usuarios (nombre, correo, password, rol) VALUES
('Ana Torres Demo','ana.torres@echosena.example.com','$2b$12$PSoKbZ.4I8knZxsC69ubuuYvpS05CMxYCW2m3EE8p1Df./CKx9Lr2','Usuario'),
('Bruno Mesa Demo','bruno.mesa@echosena.example.com','$2b$12$PSoKbZ.4I8knZxsC69ubOdKpNHvKXK29oOP3k2yXsHd3/bknIrQO','Usuario'),
('Camila Rios Demo','camila.rios@echosena.example.com','$2b$12$PSoKbZ.4I8knZxsC69ubuuYvpS05CMxYCW2m3EE8p1Df./CKx9Lr2','Usuario'),
('Diego Pardo Demo','diego.pardo@echosena.example.com','$2b$12$PSoKbZ.4I8knZxsC69ubuuYvpS05CMxYCW2m3EE8p1Df./CKx9Lr2','Usuario'),
('Elena Gil Demo','elena.gil@echosena.example.com','$2b$12$PSoKbZ.4I8knZxsC69ubuuYvpS05CMxYCW2m3EE8p1Df./CKx9Lr2','Usuario')
ON DUPLICATE KEY UPDATE nombre=VALUES(nombre);

INSERT INTO categorias (nombre, descripcion) VALUES
('[DEMO] Ciencia y tecnologia','Contenido sintético de prueba sobre ciencia y tecnología.'),
('[DEMO] Alfabetizacion digital','Contenido sintético de prueba sobre habilidades digitales.'),
('[DEMO] Comunidad','Contenido sintético de prueba sobre participación comunitaria.'),
('[DEMO] Ambiente','Contenido sintético de prueba sobre cuidado ambiental.'),
('[DEMO] Educación','Contenido sintético de prueba sobre experiencias educativas.')
ON DUPLICATE KEY UPDATE descripcion=VALUES(descripcion);

SET @u1=(SELECT id FROM usuarios WHERE correo='ana.torres@echosena.example.com' LIMIT 1);
SET @u2=(SELECT id FROM usuarios WHERE correo='bruno.mesa@echosena.example.com' LIMIT 1);
SET @u3=(SELECT id FROM usuarios WHERE correo='camila.rios@echosena.example.com' LIMIT 1);
SET @u4=(SELECT id FROM usuarios WHERE correo='diego.pardo@echosena.example.com' LIMIT 1);
SET @u5=(SELECT id FROM usuarios WHERE correo='elena.gil@echosena.example.com' LIMIT 1);
SET @c1=(SELECT id FROM categorias WHERE nombre='[DEMO] Ciencia y tecnologia' LIMIT 1);
SET @c2=(SELECT id FROM categorias WHERE nombre='[DEMO] Alfabetizacion digital' LIMIT 1);
SET @c3=(SELECT id FROM categorias WHERE nombre='[DEMO] Comunidad' LIMIT 1);
SET @c4=(SELECT id FROM categorias WHERE nombre='[DEMO] Ambiente' LIMIT 1);
SET @c5=(SELECT id FROM categorias WHERE nombre='[DEMO] Educación' LIMIT 1);

INSERT INTO noticias (usuario_id,categoria_id,titulo,contenido,estado,fecha_publicacion) VALUES
(@u1,@c1,'[FICTICIA] Laboratorio escolar de sensores','Registro sintético para demostrar una noticia publicada y su detalle.','PUBLICADO',CURRENT_TIMESTAMP),
(@u2,@c2,'[FICTICIA] Taller de navegación segura','Registro sintético para demostrar una segunda noticia publicada.','PUBLICADO',CURRENT_TIMESTAMP),
(@u3,@c3,'[FICTICIA] Asamblea de participación local','Registro sintético para demostrar una tercera noticia publicada.','PUBLICADO',CURRENT_TIMESTAMP),
(@u4,@c4,'[FICTICIA] Huerta comunitaria de prueba','Registro sintético para demostrar una cuarta noticia publicada.','PUBLICADO',CURRENT_TIMESTAMP),
(@u5,@c5,'[FICTICIA] Club de lectura experimental','Registro sintético para demostrar una quinta noticia publicada.','PUBLICADO',CURRENT_TIMESTAMP),
(@u1,@c2,'[FICTICIA] Aporte pendiente de revisión','Registro sintético para probar la cola administrativa.','PENDIENTE',NULL),
(@u2,@c3,'[FICTICIA] Aporte rechazado de ejemplo','Registro sintético para probar el motivo de rechazo.','RECHAZADO',NULL);

SET @n1=(SELECT id FROM noticias WHERE titulo='[FICTICIA] Laboratorio escolar de sensores' LIMIT 1);
SET @n2=(SELECT id FROM noticias WHERE titulo='[FICTICIA] Taller de navegación segura' LIMIT 1);
SET @n3=(SELECT id FROM noticias WHERE titulo='[FICTICIA] Asamblea de participación local' LIMIT 1);
SET @n4=(SELECT id FROM noticias WHERE titulo='[FICTICIA] Huerta comunitaria de prueba' LIMIT 1);
SET @n5=(SELECT id FROM noticias WHERE titulo='[FICTICIA] Club de lectura experimental' LIMIT 1);

INSERT INTO comentarios (noticia_id,usuario_id,contenido) VALUES
(@n1,@u2,'Comentario ficticio: el registro explica el contexto de forma clara.'),
(@n2,@u3,'Comentario ficticio: se solicita revisar la fuente asociada.'),
(@n3,@u4,'Comentario ficticio: la comunidad puede consultar el detalle.'),
(@n4,@u5,'Comentario ficticio: información útil para la demostración.'),
(@n5,@u1,'Comentario ficticio: aporte de prueba para el módulo social.');

INSERT INTO reportes (noticia_id,usuario_id,motivo,estado) VALUES
(@n1,@u2,'Reporte ficticio por fuente insuficiente.','Pendiente'),
(@n2,@u3,'Reporte ficticio por información desactualizada.','Aceptado'),
(@n3,@u4,'Reporte ficticio para probar seguimiento.','Rechazado'),
(@n4,@u5,'Reporte ficticio por título ambiguo.','Pendiente'),
(@n5,@u1,'Reporte ficticio de demostración editorial.','Pendiente');

INSERT INTO verificaciones (noticia_id,usuario_id,estado,observaciones) VALUES
(@n1,@u1,'VERIFICADA','Observación ficticia: datos consistentes en la demo.'),
(@n2,@u2,'PENDIENTE','Observación ficticia: requiere una fuente adicional.'),
(@n3,@u3,'FALSA','Observación ficticia: resultado usado para probar estados.'),
(@n4,@u4,'RECTIFICADA','Observación ficticia: se simuló una corrección.'),
(@n5,@u5,'VERIFICADA','Observación ficticia: revisión cerrada en la demo.');

INSERT INTO evidencias (verificacion_id,nombre,descripcion,url) VALUES
(1,'Ficha sintética de laboratorio','Documento ficticio generado para la demo.','https://echosena.invalid/demo/ficha-1'),
(2,'Captura sintética del taller','Recurso ficticio generado para la demo.','https://echosena.invalid/demo/ficha-2'),
(3,'Acta sintética de revisión','Recurso ficticio generado para la demo.','https://echosena.invalid/demo/ficha-3'),
(4,'Registro sintético ambiental','Recurso ficticio generado para la demo.','https://echosena.invalid/demo/ficha-4'),
(5,'Bibliografía sintética','Recurso ficticio generado para la demo.','https://echosena.invalid/demo/ficha-5');

COMMIT;
