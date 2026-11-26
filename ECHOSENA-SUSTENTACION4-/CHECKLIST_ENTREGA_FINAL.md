# Lista de comprobación de entrega final — EchoSena

## Alcance confirmado

Esta entrega no incorpora Vitest ni pruebas unitarias dla interfaz. La interfaz se valida mediante `npm run build`, ejecución funcional y prueba E2E HTTP contra el servidor real.

## Antes de la demostración

1. Instalar Python 3.12+, Node.js/npm, Git y Docker Desktop o Docker Engine.
2. Copiar `backend/.env.example` como `backend/.env` y completar la configuración.
3. Para Docker, revisar `docker-compose.yml` y ejecutar:

```bash
docker compose up --compilación
```

4. Crear el administrador temporal mediante la variable indicada en el manual.
5. Cargar el carga inicial ficticio solo en el entorno de demostración.
6. Abrir la interfaz y comprobar el inicio de sesión, catálogo, envío de noticia, cola editorial y Centro de gestión. En el Centro de gestión verificar las pestañas Resumen, Categorías, Reportes, Verificaciones, Usuarios y Evidencias.

## Verificación automatizada incluida

Desde la raíz del proyecto sin Docker:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r servidor/requirements.txt
PYTHONPATH=servidor pytest -q backend/tests
python -m compileall -q backend/app backend/tests
cd interfaz
npm install
npm run compilación
cd ..
ECHOSENA_ADMIN_PASSWORD='CONTRASEÑA_DEMO' python backend/tests/e2e_prueba rápida.py
```

Resultado mínimo esperado:

- Suite servidor: 28 pruebas aprobadas.
- `compileall PASS` en backend/app y backend/tests.
- Compilación de Vite exitoso.
- `E2E smoke PASS`.

## Prueba funcional dla interfaz

El recorrido que se debe mostrar es:

1. Abrir el catálogo público.
2. Registrarse o iniciar sesión.
3. Crear un aporte.
4. Iniciar sesión como administrador.
5. Publicar o rechazar un aporte pendiente.
6. Abrir `Centro de gestión`.
7. Crear, editar y eliminar una categoría.
8. Cambiar el estado de un reporte.
9. Crear, actualizar y eliminar una verificación.
10. Crear, editar y eliminar una evidencia.
11. Cambiar el rol de un usuario de prueba.
12. Navegar entre los seis módulos del Centro de gestión y volver al Resumen.
13. Comprobar que los errores aparecen en lenguaje comprensible.

## Respaldo

Antes de una demostración con datos que se quieran conservar:

```bash
export MYSQL_PASSWORD='...'
./database/respaldo.sh ./backups
```

La restauración exige confirmación explícita:

```bash
CONFIRM_restauración=SI_RESTAURAR_ECHOSENA ./database/restauración.sh ./backups/archivo.sql
```

Después de restaurar hay que ejecutar nuevamente la suite servidor y la prueba E2E rápida. La restauración de MySQL/Docker debe validarse en el equipo de entrega, porque el sandbox no dispone de Docker Engine para repetir ese escenario.

## Criterio honesto de validación

La suite servidor (28 pruebas) y la prueba E2E rápida fueron ejecutados en el sandbox y pasan. La interfaz compila correctamente y el recorrido interactivo en navegador fue realizado con Usuario y Administrador. La ejecución real de Docker con MySQL y los comandos `mysqldump/mysql` debe validarse en el equipo de entrega porque depende de que Docker y MySQL estén instalados y activos allí.
