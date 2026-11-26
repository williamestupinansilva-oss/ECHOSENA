# EchoSena — guía de sustentación final

**Versión:** entrega interna funcional
**Fecha de verificación:** 25 de noviembre de 2026

## 1. Qué se debe mostrar

La demostración debe cubrir dos roles: Usuario y Administrador. El flujo principal es:

1. Abrir el catálogo público.
2. Registrar una cuenta normal desde **Participar**. El registro público siempre crea rol `Usuario`.
3. Iniciar sesión con esa cuenta.
4. Crear una noticia con categoría. La noticia queda en estado `PENDIENTE`.
5. Cerrar sesión e ingresar con una cuenta Administrador previamente aprovisionada.
6. Abrir **Cola de revisión**, revisar la noticia pendiente y publicarla o rechazarla con motivo.
7. Comprobar que una noticia publicada aparece en el catálogo público.
8. Abrir **Centro de gestión**.

## 2. Recorrido del Centro de gestión

El panel administrativo fue reorganizado para que no se mezclen todos los CRUD en una sola pantalla. La navegación interna contiene seis opciones:

- **Resumen:** conteos generales, estado de operación y accesos directos.
- **Categorías:** crear, editar y eliminar categorías.
- **Reportes:** consultar, cambiar estado y eliminar reportes.
- **Verificaciones:** crear, cambiar estado y eliminar verificaciones.
- **Usuarios:** consultar, cambiar rol y eliminar cuentas, respetando la protección de la cuenta administradora activa.
- **Evidencias:** crear, editar y eliminar evidencias.

Para la demostración, abrir Categorías y Reportes como evidencia visual de que solo se muestra el módulo seleccionado. Después volver al Resumen usando **← Volver al resumen**.

## 3. Credencial administrativa de demostración

La cuenta demo utilizada durante la verificación fue:

```text
Correo: admin.demo@echosena.example.com
Contraseña: se entrega temporalmente durante la sesión de demostración
```

La contraseña no se guarda en el ZIP ni en el código. En una instalación nueva se crea mediante `backend/scripts/create_admin.py` y la variable temporal `ECHOSENA_ADMIN_PASSWORD`. Consultar `MANUAL_ARRANQUE_SUPER_DETALLADO.md`.

## 4. Comprobaciones ejecutadas

Desde la raíz del proyecto:

```bash
PYTHONPATH=servidor pytest -q backend/tests
python -m compileall -q backend/app backend/tests
cd interfaz && npm run compilación && cd ..
ECHOSENA_ADMIN_PASSWORD='CONTRASEÑA_TEMPORAL' python backend/tests/e2e_prueba rápida.py
```

Resultados registrados:

- **28 pruebas servidor aprobadas.**
- **Compilación Python aprobada.**
- **Compilación de la interfaz con Vite aprobada.**
- **Prueba E2E rápida por HTTP aprobado:** comprobación de disponibilidad, inicio de sesión y CRUD de categorías, verificaciones y evidencias.
- **Recorrido de navegador aprobado:** registro, inicio de sesión de Usuario, creación de noticia, inicio de sesión de Administrador, revisión editorial, publicación y Centro de gestión.

## 5. Mensajes y errores

La aplicación muestra mensajes generales en español para credenciales inválidas, permisos insuficientes, conflictos, validaciones, rutas inexistentes y fallos de red. No se deben mostrar trazas técnicas al usuario final.

## 6. Datos demo observados

En la sesión administrativa verificada se observaron:

| Módulo | Registros |
|---|---:|
| Usuarios | 7 |
| Categorías | 5 |
| Reportes | 5 |
| Verificaciones | 6 |
| Evidencias | 6 |

Los datos marcados como `[DEMO]` o `[FICTICIA]` son únicamente de demostración y deben reemplazarse por información aprobada antes de cualquier uso real.

## 7. Límite honesto de esta entrega

La versión está lista para una sustentación interna y demostración funcional. Docker, MySQL real del equipo, almacenamiento multimedia durable, despliegue público y políticas de producción deben validarse en el entorno donde se entregue. No se incluye Vitest: la interfaz se valida por compilación, recorrido funcional y prueba E2E rápida HTTP.


## 8. Capturas para la explicación

### Acceso administrativo

![Inicio de sesión administrativo](SUSTENTACION/RECURSOS_CAPTURAS/login_administrador.webp)

### Centro de gestión

![Resumen del Centro de gestión](SUSTENTACION/RECURSOS_CAPTURAS/resumen_centro_gestion.webp)

### Módulos separados

![Categorías](SUSTENTACION/RECURSOS_CAPTURAS/modulo_categorias.webp)

![Reportes](SUSTENTACION/RECURSOS_CAPTURAS/modulo_reportes.webp)
