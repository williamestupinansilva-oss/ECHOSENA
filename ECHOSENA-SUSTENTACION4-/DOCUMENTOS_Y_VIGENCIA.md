# EchoSena — vigencia y organización de documentos PDF

**Revisión:** 22 de noviembre de 2026  
**Base del paquete:** `ECHOSENA-main-corregido-v2.zip` (SHA-256 `4be961690d5ec4c634af5e58e64415cf45d4f4b04ae6dc2d16c2ddeb12dc70de`)  
**ZIP documental recibido:** `ECHOSENA-PDF.zip` (SHA-256 `b48e57ba69982f111467a3b9cdd5578ce7bab7041ce1044985c7cfe4bfaa6bcc`)

## Cómo quedó organizado

Las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` contienen únicamente PDFs, distribuidos en dos subcarpetas para distinguir procedencia:

- `PDF_RECIBIDOS/`: los 11 PDFs recibidos del usuario, preservados sin reexportarlos ni cambiar su contenido (7 bajo `01_ANÁLISIS_INICIAL/` y 4 bajo `02_MODELOS/`).
- `PDF_CONVERSIONES_FUENTES/`: 11 PDFs generados en esta actualización desde los archivos editables o imágenes que estaban en la versión v2 (7 conversiones de DOCX/XLSX y 4 de imágenes).

Los 11 DOCX, XLSX, JPEG y PNG originales se conservaron sin modificación en `FUENTES_ORIGINALES/01_ANÁLISIS_INICIAL/` y `FUENTES_ORIGINALES/02_MODELOS/`, fuera de las carpetas PDF-only. No se cambió código, esquema SQL ni migraciones.

## Autoridad documental

| Documento recibido | Clasificación |
|---|---|
| `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN.pdf` | **Requisito funcional declarado vigente en su contenido.** Aunque conserva «SIN_LOGIN» en el nombre, reemplaza el alcance anterior «Sin Autenticación» e incluye requisitos de registro/seguridad. No excluir login por el nombre. |
| `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/Reglas_de_Negocio_ECHOSENA.pdf` | Referencia de reglas del esquema actual. RN-02 limita roles a Usuario y Administrador; RN-03 fija Usuario por defecto para registro público; RN-22 documenta controles CRUD pendientes en la revisión que acompaña. |
| `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN_VERSION_ANTERIOR_NO_VIGENTE.pdf` y `Reglas_de_Negocio_ECHOSENA_VERSION_ANTERIOR.pdf` | **Antecedentes:** el primero está marcado no vigente y el segundo es la versión anterior de reglas. Mantener para trazabilidad, no sustituir documentos actuales. |
| Lista de funcionalidades, taller, imagen, diagramas, diccionario, MER y MR recibidos | Referencias iniciales/modelos sin declaración de versión aprobada más reciente. No prevalecen sobre el requisito y las reglas actuales en puntos discrepantes. |

Los PDFs convertidos desde fuentes editables llevan `_DESDE_DOCX_ORIGINAL`, `_DESDE_XLSX_ORIGINAL` o `_DESDE_IMAGEN_ORIGINAL` y están en `PDF_CONVERSIONES_FUENTES/`. Son exportaciones fieles de los archivos fuente archivados; **no reemplazan ni adquieren automáticamente la vigencia** del PDF recibido con el mismo tema. En particular, la conversión de un DOCX/XLSX conserva el formato/contenido del editable, que puede diferir en paginación o versión del PDF recibido.

## Calidad y límites de conversión

Los 7 archivos Word/Excel se exportaron con LibreOffice a PDF con texto seleccionable/buscable. Los cuatro libros se prepararon en copias temporales para impresión apaisada A3, ajustados a una página de ancho con paginación vertical natural y encabezados repetidos; los originales no se modificaron. La inspección de texto encontró cobertura completa de los textos fuente relevantes.

Las cuatro imágenes se incrustaron en páginas PDF sin recortarlas ni interpolarlas: diagramas/MER/MR conservan respectivamente 2403×1368, 2433×1292 y 1973×1165 píxeles a 200 ppi; la captura de WhatsApp conserva 785×452 píxeles a 120 ppi. La captura original tiene menor resolución; convertirla a PDF no crea detalle nuevo ni equivale a restaurar la imagen.

## Inventario PDF por procedencia

**01 — PDFs recibidos (7):** `Lista_de_Funcionalidades_ECHOSENA.pdf`, `REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN.pdf`, `REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN_VERSION_ANTERIOR_NO_VIGENTE.pdf`, `Reglas_de_Negocio_ECHOSENA.pdf`, `Reglas_de_Negocio_ECHOSENA_VERSION_ANTERIOR.pdf`, `Taller Diagnóstico Inicial del Proyecto de Software.pdf` y `WhatsApp Image 2026-08-28 at 14.21.29.pdf`.

**01 — Conversiones desde fuentes (7):** las cinco fuentes editables (lista, dos requisitos y dos reglas) generan PDFs con sufijo `_DESDE_XLSX_ORIGINAL` o `_DESDE_DOCX_ORIGINAL`; también `Taller Diagnóstico Inicial del Proyecto de Software_DESDE_DOCX_ORIGINAL.pdf` y `WhatsApp Image 2026-08-28 at 14.21.29_DESDE_IMAGEN_ORIGINAL.pdf`.

**02 — PDFs recibidos (4):** `Diagramas de Caso de Uso.pdf`, `Diccionario_de_Datos_ECHOSENA.pdf`, `MER.pdf` y `MR.pdf`.

**02 — Conversiones desde fuentes (4):** `Diagramas de Caso de Uso_DESDE_IMAGEN_ORIGINAL.pdf`, `Diccionario_de_Datos_ECHOSENA_DESDE_XLSX_ORIGINAL.pdf`, `MER_DESDE_IMAGEN_ORIGINAL.pdf` y `MR_DESDE_IMAGEN_ORIGINAL.pdf`. En total, las dos carpetas contienen **22 PDFs** y ningún archivo de otro tipo.

## Decisiones todavía pendientes

La nueva presentación PDF no resuelve diferencias de dominio. Siguen pendientes la decisión sobre el rol Verificador; la semántica/visibilidad de `REPORTADO`; las reglas de borrado en cascada; si una noticia admite verificaciones múltiples; si se permiten reportes anónimos; y la normalización de estados (`PUBLICADA`/`PUBLICADO`) entre requisitos, modelos, esquema y código. No introducir esos cambios sin una decisión aprobada.
