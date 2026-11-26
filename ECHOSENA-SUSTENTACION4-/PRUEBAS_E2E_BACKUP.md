# Pruebas de cierre de EchoSena

## 1. Suite servidor

Desde la raíz del proyecto:

```bash
source .venv/bin/activate
pytest -q backend/tests
```

La suite cubre modelos, controladores, validaciones, autorización, rutas y configuración de base de datos.

## 2. Prueba E2E rápida contra una instancia levantada

Esta prueba no usa mocks: llama por HTTP al servidor real, inicia sesión y crea, consulta, actualiza y elimina registros. Se ejecuta con el servidor ya levantado y un carga inicial cargado.

```bash
export ECHOSENA_BASE_URL=http://127.0.0.1:8000
export ECHOSENA_ADMIN_EMAIL=admin.demo@echosena.example.com
export ECHOSENA_ADMIN_PASSWORD='CONTRASEÑA_DEMO'
python backend/tests/e2e_prueba rápida.py
```

Resultado esperado:

```text
E2E prueba rápida PASS: comprobación de disponibilidad, inicio de sesión, listados y CRUD de categorías/verificaciones/evidencias.
```

La prueba deja limpio su propio conjunto de datos: crea una categoría, verificación y evidencia identificables, las actualiza y finalmente las elimina.

## 3. Prueba visual dla interfaz

Con servidor y interfaz levantados, entrar al interfaz, iniciar sesión como administrador y abrir `Centro de gestión`. Se comprueba manualmente:

1. Aparecen los conteos de usuarios, categorías, reportes, verificaciones y evidencias en el Resumen.
2. Se crea una categoría y aparece en la lista.
3. Se cambia el estado de un reporte y una verificación.
4. Se crea una verificación y una evidencia.
5. Se elimina cada registro de prueba mediante confirmación.
6. Se navega entre Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias; solo queda visible el módulo seleccionado.
7. Los errores se muestran en una alerta entendible, sin trazas técnicas.

Esta comprobación visual se ejecutó en el navegador sandbox el 25 de noviembre de 2026 y complementa, pero no reemplaza, la prueba E2E rápida automatizado.

## 4. Respaldo

```bash
export MYSQL_PASSWORD='...'
./database/respaldo.sh ./backups
```

El script genera un `.sql` y su `.sha256`. Se debe conservar el par de archivos.

## 5. Restauración controlada

La restauración es destructiva para los datos actuales y por eso requiere una variable de confirmación explícita:

```bash
export MYSQL_PASSWORD='...'
CONFIRM_restauración=SI_RESTAURAR_ECHOSENA ./database/restauración.sh ./backups/echosena_YYYYMMDD_HHMMSS.sql
```

Después de restaurar se ejecutan nuevamente `pytest -q backend/tests` y `python backend/tests/e2e_smoke.py`. Si cualquiera falla, la restauración no se considera aceptada.
