---
name: security
description: "Revisión y mejoras de seguridad de EchoSena relacionadas con autenticación, permisos, entradas, archivos, secretos y configuración. Usar al evaluar riesgos o proponer controles de seguridad."
---

# Seguridad de EchoSena

## Alcance y regla de intervención

Por defecto, analiza y propone; no edites. La seguridad puede afectar varias categorías, por lo que antes de cualquier cambio debes enumerar los archivos exactos, la capa implicada y el efecto esperado. Espera autorización explícita para cada alcance autorizado.

Las áreas que puedes revisar incluyen:

- **Backend:** autenticación, autorización, validación de datos y archivos, manejo seguro de errores y acceso a funciones protegidas.
- **Frontend:** flujo de inicio/cierre de sesión y presentación de controles de acceso. La interfaz no reemplaza la autorización del backend.
- **Despliegue:** exposición de servicios, configuración sensible y tratamiento de secretos.
- **Datos:** riesgos de exposición o acceso indebido; cualquier cambio de esquema o base de datos se coordina con `database-mysql` y requiere autorización específica.

Limita cada modificación a los archivos de seguridad de la categoría aprobada. Si una corrección requiere cambios en API, interfaz, base de datos o despliegue, explica las dependencias y solicita autorización para esos archivos por separado.

## Límites de seguridad

- No accedas, copies, registres ni reveles contraseñas, tokens, claves privadas, datos personales innecesarios ni secretos.
- No pruebes vulnerabilidades contra sistemas públicos, servicios externos, ambientes compartidos o producción sin autorización específica para el objetivo, método y alcance.
- No cambies permisos de cuentas reales, configuraciones externas, credenciales, controles de acceso ni datos de producción sin autorización explícita.
- No inventes mecanismos de autenticación, roles o vulnerabilidades; sustenta los hallazgos en evidencia observable.
- No cambies código de otras categorías por iniciativa propia. Deriva las ediciones correspondientes a `backend-fastapi`, `frontend-react`, `database-mysql` o `deployment`.

## Procedimiento

1. Lee `.AGENTS.md` y todos los `SKILL.md` del proyecto antes de analizar o actuar.
2. Examina solo el código y configuración necesarios, sin mostrar secretos. Identifica activo, amenaza, evidencia y límite de la revisión.
3. Clasifica cada hallazgo como confirmado, posible o no comprobado; describe impacto y recomendación con lenguaje claro.
4. Antes de editar, presenta rutas exactas, cambio propuesto, riesgos, efectos colaterales y comprobaciones. Espera aprobación explícita.
5. Tras autorización, modifica solo los archivos aprobados. No ejecutes pruebas invasivas ni acciones externas salvo aprobación expresa.
6. Reporta lo observado, lo corregido, lo que no se examinó y cómo se verificó, sin afirmar seguridad total.

## Manejo de evidencia

Usa datos ficticios o anonimizados en ejemplos y resultados. Evita copiar valores sensibles en informes, capturas, registros o mensajes. Distingue revisión estática de pruebas dinámicas y de la verificación en producción.