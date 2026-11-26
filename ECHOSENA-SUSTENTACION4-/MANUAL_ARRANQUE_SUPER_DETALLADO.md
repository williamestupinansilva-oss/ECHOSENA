# Manual de arranque de EchoSena: menú de rutas y paso a paso

Este manual tiene dos caminos completamente separados. Elige **una sola ruta** en el primer arranque; no mezcles los comandos de Docker con los comandos nativos.

## Menú principal: elige una ruta

| Opción | Cuándo elegirla | Qué debes instalar | Sección que debes seguir |
|---|---|---|---|
| **Ruta 1: con Docker** | No quieres instalar Python, Node.js ni MySQL manualmente. | Docker Desktop en Windows/macOS o Docker Engine + Compose en Linux. | [Ir a Ruta 1: Docker](#ruta-1-con-docker) |
| **Ruta 2: sin Docker** | Quieres ejecutar cada componente directamente en el equipo. | Git, Python, pip, venv, Node.js, npm y MySQL Server. | [Ir a Ruta 2: sin Docker](#ruta-2-sin-docker) |

### Decisión rápida

- Si tienes Docker Desktop abierto, elige **Ruta 1**.
- Si no tienes Docker y puedes instalar Python, Node.js y MySQL, elige **Ruta 2**.
- Si ya empezaste una ruta y quieres cambiar a la otra, detén primero los procesos de la ruta anterior. No ejecutes simultáneamente dos MySQL ni dos backends en los mismos puertos.
- En cualquiera de las dos rutas, el navegador termina abriendo `http://localhost:5173` y la API queda disponible en `http://localhost:8000`.

## Ruta 1: con Docker

Sigue desde aquí hasta el final de la sección Docker. Esta ruta crea tres contenedores y no necesita que Python, Node.js o MySQL estén instalados fuera de Docker.

### 1. Qué se va a instalar y qué hace cada parte

EchoSena se ejecuta con tres contenedores:

| Contenedor | Función | Dirección local |
|---|---|---|
| `echosena-db` | MySQL 8.4, tablas y datos de demostración | No se abre directamente en el navegador |
| `echosena-backend` | API FastAPI | http://localhost:8000 |
| `echosena-frontend` | React servido por Vite | http://localhost:5173 |

Docker Compose crea una red interna. El frontend llama a `/api`; Vite reenvía esas solicitudes al servicio interno llamado `backend`. El backend se conecta a MySQL usando el nombre interno `db`, no `localhost`.

## 2. Requisitos previos

### Windows

1. Instala Docker Desktop desde https://www.docker.com/products/docker-desktop/.
2. Abre Docker Desktop.
3. Espera a que aparezca el estado **Docker Engine running**.
4. Abre PowerShell.
5. Comprueba la instalación:

```powershell
docker --version
docker compose version
```

Deben aparecer dos versiones. Si PowerShell dice que `docker` no se reconoce, Docker Desktop no está instalado, no está iniciado o no está disponible en el `PATH`.

### Ubuntu o Debian

Instala Docker Engine y Compose siguiendo la documentación oficial de Docker. Después comprueba:

```bash
docker --version
docker compose version
sudo systemctl start docker
sudo systemctl enable docker
```

Si el usuario no puede ejecutar Docker sin `sudo`, agrega el usuario al grupo Docker y vuelve a iniciar sesión:

```bash
sudo usermod -aG docker "$USER"
```

Mientras no se haya cerrado y abierto la sesión, se puede anteponer `sudo` a los comandos Docker.

### macOS

1. Instala y abre Docker Desktop.
2. Abre Terminal.
3. Ejecuta:

```bash
docker --version
docker compose version
```

## 3. Obtener y ubicar el proyecto

Descarga el archivo `ECHOSENA-entrega-interna-final.zip` y descomprímelo.

### Ruta recomendada en Windows

Crea esta carpeta:

```text
C:\ECHOSENA\ECHOSENA-entrega-interna
```

Después de descomprimir, verifica que dentro de esa carpeta existan estos archivos:

```text
C:\ECHOSENA\ECHOSENA-entrega-interna\docker-compose.yml
C:\ECHOSENA\ECHOSENA-entrega-interna\database\schema.sql
C:\ECHOSENA\ECHOSENA-entrega-interna\database\seed.sql
C:\ECHOSENA\ECHOSENA-entrega-interna\backend\Dockerfile
C:\ECHOSENA\ECHOSENA-entrega-interna\frontend\Dockerfile
```

Abre PowerShell y entra exactamente a la carpeta:

```powershell
cd C:\ECHOSENA\ECHOSENA-entrega-interna
Get-Location
Get-ChildItem docker-compose.yml
```

`Get-Location` debe mostrar `C:\ECHOSENA\ECHOSENA-entrega-interna` y `Get-ChildItem` debe mostrar el archivo `docker-compose.yml`.

### Ruta recomendada en Linux o macOS

Si la carpeta quedó en `/home/USUARIO/ECHOSENA-entrega-interna`, entra así:

```bash
cd /home/USUARIO/ECHOSENA-entrega-interna
pwd
ls -la docker-compose.yml database/schema.sql database/seed.sql backend/Dockerfile frontend/Dockerfile
```

En el sandbox de esta entrega la ruta de trabajo fue:

```bash
cd /home/ubuntu/ECHOSENA-entrega-interna
```

No escribas literalmente `/home/USUARIO` si tu usuario tiene otro nombre. Sustitúyelo por la ruta que muestra `pwd`.

## 4. Primer arranque con Docker

Este es el orden exacto. Ejecuta todos los comandos desde la raíz del proyecto, es decir, desde la carpeta que contiene `docker-compose.yml`.

### Windows PowerShell, Linux y macOS

```bash
docker compose config
docker compose build
docker compose up -d
```

Qué hace cada comando:

- `docker compose config` revisa la sintaxis de `docker-compose.yml` sin iniciar contenedores.
- `docker compose build` construye la imagen del backend y la del frontend.
- `docker compose up -d` inicia MySQL, FastAPI y Vite en segundo plano.

Consulta el estado:

```bash
docker compose ps
```

La columna de estado debe mostrar los servicios activos. MySQL puede tardar unos segundos más que los demás porque crea las tablas y ejecuta el seed.

Espera 20 segundos y revisa los logs:

```bash
docker compose logs --tail=80 db backend frontend
```

No continúes si aparecen errores repetidos de conexión a MySQL. En ese caso, revisa la sección de errores comunes al final.

## 5. Crear el Administrador temporal

El seed normal crea usuarios de demostración, pero no guarda una contraseña de Administrador en el proyecto. El Administrador se crea después mediante una variable de entorno temporal.

### Linux o macOS

Desde la raíz del proyecto ejecuta:

```bash
read -s ECHOSENA_ADMIN_PASSWORD
export ECHOSENA_ADMIN_PASSWORD
docker compose exec -T -e ECHOSENA_ADMIN_PASSWORD="$ECHOSENA_ADMIN_PASSWORD" backend python scripts/create_admin.py
unset ECHOSENA_ADMIN_PASSWORD
```

Cuando `read -s` espere la contraseña, escribe una contraseña de al menos 8 caracteres y presiona Enter. No se verá en pantalla. Para la demostración de esta entrega se utilizó una contraseña temporal entregada por separado; no la guardes dentro de un archivo.

### Windows PowerShell

Desde la raíz del proyecto ejecuta:

```powershell
$env:ECHOSENA_ADMIN_PASSWORD = Read-Host "Escribe la contraseña temporal del Administrador" -AsSecureString
$plainPassword = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($env:ECHOSENA_ADMIN_PASSWORD))
docker compose exec -T -e ECHOSENA_ADMIN_PASSWORD="$plainPassword" backend python scripts/create_admin.py
Remove-Variable ECHOSENA_ADMIN_PASSWORD
Remove-Variable plainPassword
```

Si tu versión de PowerShell no permite pasar correctamente la variable temporal, usa esta alternativa sencilla y elimina inmediatamente la variable después:

```powershell
$env:ECHOSENA_ADMIN_PASSWORD = Read-Host "Escribe la contraseña temporal del Administrador"
docker compose exec -T -e ECHOSENA_ADMIN_PASSWORD="$env:ECHOSENA_ADMIN_PASSWORD" backend python scripts/create_admin.py
Remove-Item Env:ECHOSENA_ADMIN_PASSWORD
```

El correo del administrador de demostración es:

```text
admin.demo@echosena.example.com
```

El script imprime `Administrador listo` si la operación fue correcta. Si dice `Falta ECHOSENA_ADMIN_PASSWORD`, la contraseña no llegó al contenedor y debes repetir el comando.

## 6. Abrir la aplicación

Abre un navegador y visita:

```text
http://localhost:5173
```

Para comprobar directamente el backend visita:

```text
http://localhost:8000
http://localhost:8000/docs
```

La primera dirección debe responder con un JSON parecido a:

```json
{"mensaje":"EchoSena API funcionando","version":"1.1.0"}
```

En la interfaz frontend debes ver las noticias ficticias publicadas. Para acceder al panel administrativo:

1. Pulsa **Iniciar sesión**.
2. Escribe `admin.demo@echosena.example.com`.
3. Escribe la contraseña temporal que acabas de configurar.
4. Pulsa **Entrar**.
5. Debes ver **Cola de revisión** y **Centro de gestión**.
6. El Centro de gestión debe mostrar los registros del seed.

## 7. Qué datos carga automáticamente el seed

En el primer arranque de un volumen MySQL nuevo se ejecutan, en este orden:

```text
01-schema.sql: crea la base y las tablas
02-seed.sql: crea datos ficticios de usuarios, categorías, noticias, comentarios, reportes, verificaciones y evidencias
```

El seed contiene al menos cinco registros en cada entidad secundaria principal. Todos los datos son ficticios. Los correos usan `example.com`, un dominio reservado para ejemplos.

Importante: MySQL solo ejecuta los archivos de `/docker-entrypoint-initdb.d` cuando el volumen está vacío. Si ya levantaste Docker antes y modificaste el seed, el seed no se repetirá automáticamente.

## 8. Reiniciar sin borrar datos

Para reiniciar los contenedores manteniendo la base:

```bash
docker compose restart
```

Para detenerlos sin eliminar los datos:

```bash
docker compose down
```

Para volver a levantarlos:

```bash
docker compose up -d
```

## 9. Rehacer completamente la base y volver a ejecutar el seed

Este procedimiento borra la base MySQL y los archivos multimedia guardados en los volúmenes Docker. Úsalo únicamente para una demo o desarrollo. No lo ejecutes sobre datos reales.

```bash
docker compose down -v
docker compose up -d --build
```

Espera a que MySQL esté saludable:

```bash
docker compose ps
docker compose logs --tail=100 db
```

Después vuelve a crear el Administrador con el procedimiento de la sección 5.

## 10. Ver comandos ejecutados dentro de un contenedor

Ver todos los contenedores del proyecto:

```bash
docker compose ps
```

Abrir una terminal dentro del backend:

```bash
docker compose exec backend sh
```

Dentro del contenedor puedes comprobar la configuración sin imprimir la contraseña:

```sh
python -c "from app.config.database import engine; print(engine.url.render_as_string(hide_password=True))"
exit
```

Abrir MySQL:

```bash
docker compose exec db mysql -u echosena_app -pechosena_app_demo_2026 echosena_db
```

Dentro de MySQL puedes contar registros:

```sql
SELECT COUNT(*) FROM usuarios;
SELECT COUNT(*) FROM categorias;
SELECT COUNT(*) FROM noticias;
SELECT COUNT(*) FROM comentarios;
SELECT COUNT(*) FROM reportes;
SELECT COUNT(*) FROM verificaciones;
SELECT COUNT(*) FROM evidencias;
EXIT;
```

## 11. Probar la API desde la terminal

### Linux, macOS y Git Bash

```bash
curl http://localhost:8000/
curl http://localhost:8000/api/noticias/
```

Login administrativo:

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"correo":"admin.demo@echosena.example.com","password":"CONTRASEÑA_TEMPORAL"}'
```

Sustituye `CONTRASEÑA_TEMPORAL` por la contraseña elegida. No pegues una contraseña real en scripts compartidos.

### PowerShell

```powershell
Invoke-RestMethod http://localhost:8000/
Invoke-RestMethod http://localhost:8000/api/noticias/
```

## 12. Crear una cuenta normal desde la interfaz

1. Abre `http://localhost:5173`.
2. Pulsa **Participar**.
3. Escribe nombre, correo y contraseña.
4. Pulsa **Crear cuenta de Usuario**.
5. La cuenta se crea con rol `Usuario`; el registro público no puede crear Administradores.
6. Luego inicia sesión con el correo y contraseña recién creados.

Si el correo ya existe, la aplicación muestra un mensaje entendible de conflicto. Si falta un campo o la contraseña no cumple la validación, la aplicación muestra un mensaje de validación sin mostrar errores técnicos.

## 13. Errores comunes y solución

### `docker: command not found` o `docker no se reconoce`

Instala Docker Desktop en Windows/macOS o Docker Engine en Linux. Luego cierra y vuelve a abrir la terminal.

### `Cannot connect to the Docker daemon`

Abre Docker Desktop. En Linux ejecuta:

```bash
sudo systemctl start docker
sudo systemctl status docker
```

### El puerto 5173 ya está ocupado

Comprueba qué proceso usa el puerto. En Linux/macOS:

```bash
lsof -i :5173
```

En Windows PowerShell:

```powershell
Get-NetTCPConnection -LocalPort 5173
```

Detén el proceso que ocupa el puerto o cambia el puerto del frontend en `docker-compose.yml`, por ejemplo `5174:5173`; después abre `http://localhost:5174`.

### El puerto 8000 ya está ocupado

Compruébalo con:

```bash
lsof -i :8000
```

En Windows:

```powershell
Get-NetTCPConnection -LocalPort 8000
```

Detén el proceso anterior o cambia el puerto externo a `8001:8000`. El frontend sigue usando el puerto interno 8000 del contenedor.

### Backend muestra `Can't connect to MySQL server`

MySQL puede estar todavía iniciando. Ejecuta:

```bash
docker compose logs -f db
```

Espera hasta que aparezca que MySQL está listo para conexiones. Luego revisa:

```bash
docker compose restart backend
```

### Se ven cero noticias o el seed no cambió

El volumen ya tenía datos. Para rehacer la demo:

```bash
docker compose down -v
docker compose up -d --build
```

Esto borra los datos del volumen. No lo hagas si necesitas conservar información.

### El login dice `Correo o contraseña no válidos`

Confirma que hayas creado el Administrador con `scripts/create_admin.py`, que usas exactamente `admin.demo@echosena.example.com` y que escribes la contraseña elegida durante ese paso. Puedes volver a actualizar la cuenta ejecutando otra vez el script con una nueva variable temporal.

### El frontend abre, pero las noticias no cargan

Revisa que el backend esté activo:

```bash
curl http://localhost:8000/
docker compose logs --tail=100 backend frontend
```

No cambies el proxy a `localhost` dentro de Docker: entre contenedores el backend se llama `backend`.

## 14. Actualizar el código y reconstruir

Después de modificar backend o frontend:

```bash
docker compose down
docker compose build --no-cache
docker compose up -d
```

No uses `down -v` salvo que quieras borrar la base y repetir el seed.

## 15. Archivos importantes para quien mantenga el proyecto

Desde la raíz del proyecto:

```text
docker-compose.yml                         Orquesta MySQL, backend y frontend
backend/Dockerfile                         Imagen FastAPI
backend/scripts/create_admin.py             Crea el Administrador temporal
frontend/Dockerfile                        Imagen Vite
frontend/vite.config.js                    Proxy local o Docker
database/schema.sql                         Tablas MySQL
database/seed.sql                          Datos ficticios iniciales
MANUAL_ARRANQUE_SUPER_DETALLADO.md         Este manual
```

## 16. Nota de seguridad

Los valores incluidos en `docker-compose.yml` son únicamente para desarrollo y demostración local. Antes de compartir, publicar o desplegar EchoSena se deben cambiar las contraseñas de MySQL, el secreto JWT y cualquier credencial de administrador. Nunca se deben guardar contraseñas personales, claves de producción o archivos `.env` dentro del ZIP.

El almacenamiento multimedia configurado con un volumen Docker conserva archivos mientras exista el volumen, pero sigue siendo una solución de desarrollo. Para producción se requiere almacenamiento persistente con copias de seguridad y una política de acceso definida.


# Ruta 2: sin Docker

Esta ruta es para quien quiere ejecutar Python, MySQL, Node.js y Vite directamente en el equipo. Si se eligió la Ruta 1, no ejecutes estas instrucciones. Si se eligió esta ruta, no necesitas `docker compose`.

## A.1. Instalar las herramientas necesarias

Debe tener instalados:

- Git.
- Python 3.12 o compatible con las dependencias del proyecto.
- `pip` y `venv` de Python.
- Node.js 22 o compatible y npm.
- MySQL Server 8.x.
- Un cliente MySQL para ejecutar comandos.

Comprobar todo en Linux/macOS:

```bash
git --version
python3 --version
python3 -m pip --version
node --version
npm --version
mysql --version
```

Comprobar todo en Windows PowerShell:

```powershell
git --version
py --version
py -m pip --version
node --version
npm --version
mysql --version
```

Si un comando no existe, instala esa herramienta antes de continuar. En Windows, durante la instalación de Python activa la opción **Add Python to PATH**. En Docker Desktop no es necesario instalar Python, Node ni MySQL para la ruta Docker.

## A.2. Clonar el proyecto desde Git

Necesitas la URL real del repositorio. Sustituye `<URL_DEL_REPOSITORIO>` por esa URL; no escribas los signos `< >`.

Linux/macOS:

```bash
cd /home/$USER
git clone <URL_DEL_REPOSITORIO> ECHOSENA
echosena_dir="$(pwd)/ECHOSENA"
cd "$echosena_dir"
pwd
ls -la
```

Windows PowerShell:

```powershell
cd $HOME
git clone <URL_DEL_REPOSITORIO> ECHOSENA
cd $HOME\ECHOSENA
Get-Location
Get-ChildItem
```

La raíz correcta debe contener `backend`, `frontend`, `database`, `docker-compose.yml` y `README.md`. Compruébalo:

Linux/macOS:

```bash
test -f docker-compose.yml && echo "Raíz correcta"
test -f backend/requirements.txt && echo "Backend encontrado"
test -f frontend/package.json && echo "Frontend encontrado"
test -f database/schema.sql && echo "Schema encontrado"
```

Windows PowerShell:

```powershell
Test-Path docker-compose.yml
Test-Path backend\requirements.txt
Test-Path frontend\package.json
Test-Path database\schema.sql
```

Si no se usa Git y se recibió un ZIP, descomprímelo, entra en la carpeta interna que contiene `backend` y `frontend`, y usa esa carpeta como raíz del proyecto.

## A.3. Crear la base MySQL nativa

Inicia el servicio MySQL antes de crear la base.

Ubuntu/Debian:

```bash
sudo systemctl start mysql
sudo systemctl enable mysql
sudo systemctl status mysql
```

macOS con Homebrew:

```bash
brew services start mysql
mysqladmin ping
```

Windows PowerShell, si MySQL fue instalado como servicio:

```powershell
Get-Service *mysql*
Start-Service MySQL80
```

El nombre exacto del servicio puede ser diferente. Usa el nombre que muestre `Get-Service`.

Entra a MySQL como usuario administrador:

```bash
mysql -u root -p
```

En PowerShell se usa el mismo comando:

```powershell
mysql -u root -p
```

Escribe la contraseña de root cuando MySQL la solicite. Dentro de MySQL ejecuta:

```sql
CREATE DATABASE IF NOT EXISTS echosena_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'echosena_app'@'localhost'
  IDENTIFIED BY 'cambie_esta_contrasena';

GRANT ALL PRIVILEGES ON echosena_db.* TO 'echosena_app'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

Si tu instalación no permite crear usuarios, puedes usar temporalmente un usuario MySQL existente, pero debes colocar ese usuario y contraseña en el archivo `backend/.env`. No uses el usuario root como configuración permanente de la aplicación.

Carga las tablas desde la raíz del proyecto:

```bash
mysql -u root -p echosena_db < database/schema.sql
```

Si `schema.sql` incluye su propio `CREATE DATABASE` y `USE`, también es válido ejecutarlo así:

```bash
mysql -u root -p < database/schema.sql
```

Carga los datos ficticios:

```bash
mysql -u root -p echosena_db < database/seed.sql
```

Comprueba las tablas y cantidades:

```bash
mysql -u root -p echosena_db -e "SHOW TABLES;"
mysql -u root -p echosena_db -e "SELECT COUNT(*) AS usuarios FROM usuarios; SELECT COUNT(*) AS categorias FROM categorias; SELECT COUNT(*) AS noticias FROM noticias; SELECT COUNT(*) AS comentarios FROM comentarios; SELECT COUNT(*) AS reportes FROM reportes; SELECT COUNT(*) AS verificaciones FROM verificaciones; SELECT COUNT(*) AS evidencias FROM evidencias;"
```

Debes ver al menos cinco categorías, cinco comentarios, cinco reportes, cinco verificaciones y cinco evidencias. El seed actual contiene más de cinco noticias y usuarios de demostración.

## A.4. Configurar exactamente `backend/.env`

Desde la raíz del proyecto copia el ejemplo:

Linux/macOS:

```bash
cp backend/.env.example backend/.env
```

Windows PowerShell:

```powershell
Copy-Item backend\.env.example backend\.env
```

Abre `backend/.env` y reemplaza su contenido por una configuración equivalente a esta. Cambia `DB_PASSWORD` por la contraseña real del usuario MySQL que acabas de crear y cambia `JWT_SECRET` por una cadena privada de mínimo 32 caracteres.

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=echosena_db
DB_USER=echosena_app
DB_PASSWORD=cambie_esta_contrasena
DB_ECHO=false

JWT_SECRET=CAMBIE_ESTA_CADENA_POR_UN_SECRETO_LOCAL_DE_MINIMO_32_CARACTERES
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_MINUTES=30

API_HOST=127.0.0.1
API_PORT=8000

# Opcional; puede quedar comentado.
# ECHOSENA_MEDIA_DIR=/ruta/privada/echosena-media
```

No pongas comillas alrededor de los valores salvo que sepas que el parser de configuración las necesita. No escribas espacios antes o después del signo `=`. No compartas este archivo ni lo subas a Git.

Para generar un secreto JWT en Linux/macOS:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
```

Para generarlo en Windows PowerShell:

```powershell
py -c "import secrets; print(secrets.token_urlsafe(48))"
```

Copia el resultado en `JWT_SECRET`.

Comprueba que el archivo existe sin imprimir la contraseña:

Linux/macOS:

```bash
ls -l backend/.env
grep -E '^(DB_HOST|DB_PORT|DB_NAME|DB_USER|DB_ECHO|JWT_ALGORITHM|JWT_ACCESS_TOKEN_MINUTES|API_HOST|API_PORT)=' backend/.env
```

Windows PowerShell:

```powershell
Get-Item backend\.env
Get-Content backend\.env | Where-Object { $_ -match '^(DB_HOST|DB_PORT|DB_NAME|DB_USER|DB_ECHO|JWT_ALGORITHM|JWT_ACCESS_TOKEN_MINUTES|API_HOST|API_PORT)=' }
```

No ejecutes `cat backend/.env` ni `Get-Content backend\.env` para compartir el resultado, porque podría mostrar contraseñas.

## A.5. Crear el entorno virtual e instalar backend

Desde la raíz del proyecto:

Linux/macOS:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import fastapi, sqlalchemy, pymysql, bcrypt; print('Dependencias backend OK')"
```

Windows PowerShell:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -c "import fastapi, sqlalchemy, pymysql, bcrypt; print('Dependencias backend OK')"
```

Si PowerShell bloquea la activación de scripts, ejecuta PowerShell como usuario normal y usa:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Cierra y abre PowerShell, vuelve a `backend` y activa `.venv` otra vez.

Desde `backend`, verifica que el proyecto pueda importar la configuración:

```bash
PYTHONPATH=. python -c "from app.config.database import engine; print(engine.url.render_as_string(hide_password=True))"
```

En Windows PowerShell usa:

```powershell
$env:PYTHONPATH = "."
python -c "from app.config.database import engine; print(engine.url.render_as_string(hide_password=True))"
```

El resultado debe mostrar una URL MySQL con la contraseña oculta. Si aparece un error de variables faltantes, revisa `backend/.env` y que estés ejecutando el comando desde `backend`.

## A.6. Probar backend antes de levantarlo

Desde `backend`, con el entorno virtual activo:

Linux/macOS:

```bash
PYTHONPATH=. pytest -q
python -m compileall -q app tests
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "."
pytest -q
python -m compileall -q app tests
```

La prueba correcta debe terminar con todos los tests aprobados. Si el test de conexión no puede ejecutarse, comprueba MySQL y vuelve a validar la URL sin mostrar la contraseña.

## A.7. Levantar el backend

Desde `backend`, con `.venv` activo:

Linux/macOS:

```bash
PYTHONPATH=. uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "."
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

No cierres esta terminal. Si el backend arrancó correctamente, debe mostrar que Uvicorn está escuchando en `http://127.0.0.1:8000`.

Abre otra terminal y verifica:

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/api/categorias/
curl http://127.0.0.1:8000/api/noticias/
```

En PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/
Invoke-RestMethod http://127.0.0.1:8000/api/categorias/
Invoke-RestMethod http://127.0.0.1:8000/api/noticias/
```

También puedes abrir `http://127.0.0.1:8000/docs` en el navegador.

## A.8. Configurar el frontend

Abre una tercera terminal. Vuelve a la raíz del proyecto:

Linux/macOS:

```bash
cd /ruta/real/ECHOSENA/frontend
npm install
npm run build
```

Windows PowerShell:

```powershell
cd C:\ruta\real\ECHOSENA\frontend
npm install
npm run build
```

Si `npm run build` termina con una carpeta `dist`, la compilación está correcta.

La configuración normal usa el proxy de Vite y no requiere un `.env` del frontend. Si necesitas declarar explícitamente la API, crea `frontend/.env` con:

```dotenv
VITE_API_URL=/api
```

No uses `VITE_API_URL=http://127.0.0.1:8000/api` salvo que entiendas que así se evita el proxy de Vite. La configuración recomendada es `/api`.

Levanta Vite:

```bash
npm run dev -- --host 127.0.0.1 --port 5173
```

En PowerShell se usa el mismo comando:

```powershell
npm run dev -- --host 127.0.0.1 --port 5173
```

No cierres esta tercera terminal. Abre `http://127.0.0.1:5173`.

## A.9. Verificación completa en el navegador

Realiza estas comprobaciones en orden:

1. La portada carga sin pantalla en blanco.
2. Aparecen las noticias públicas del seed.
3. El buscador filtra una noticia.
4. El filtro de categoría cambia el listado.
5. El botón **Ver detalle** abre una noticia.
6. **Participar** abre el formulario de registro.
7. Crea un usuario normal con un correo de ejemplo que no exista.
8. Cierra o completa el registro y vuelve a iniciar sesión.
9. Comprueba que el usuario normal ve **Mis aportes** y **Enviar noticia**.
10. Envía una noticia de prueba; debe quedar en estado pendiente.
11. Inicia sesión como Administrador usando la cuenta creada por `create_admin.py` o una cuenta Administrador provisionada de forma controlada.
12. Comprueba **Cola de revisión**.
13. Comprueba **Centro de gestión**.
14. Publica o rechaza la noticia pendiente.
15. Cierra sesión y confirma que el menú vuelve a la vista pública.

## A.10. Crear Administrador en una instalación nativa

El script requiere que `backend/.env` tenga una conexión válida a MySQL y que el entorno virtual esté activo. Desde `backend`:

Linux/macOS:

```bash
read -s ECHOSENA_ADMIN_PASSWORD
export ECHOSENA_ADMIN_PASSWORD
python scripts/create_admin.py
unset ECHOSENA_ADMIN_PASSWORD
```

Windows PowerShell:

```powershell
$env:ECHOSENA_ADMIN_PASSWORD = Read-Host "Contraseña temporal del Administrador"
python scripts/create_admin.py
Remove-Item Env:ECHOSENA_ADMIN_PASSWORD
```

El correo por defecto es `admin.demo@echosena.example.com`. Para cambiarlo solo en esa ejecución:

Linux/macOS:

```bash
export ECHOSENA_ADMIN_EMAIL='admin.demo@echosena.example.com'
python scripts/create_admin.py
unset ECHOSENA_ADMIN_EMAIL
```

PowerShell:

```powershell
$env:ECHOSENA_ADMIN_EMAIL = 'admin.demo@echosena.example.com'
python scripts/create_admin.py
Remove-Item Env:ECHOSENA_ADMIN_EMAIL
```

## A.11. Orden recomendado de tres terminales

Para no perderse, usa exactamente estas tres terminales:

**Terminal 1: backend**

```bash
cd /ruta/real/ECHOSENA/backend
source .venv/bin/activate
PYTHONPATH=. uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2: frontend**

```bash
cd /ruta/real/ECHOSENA/frontend
npm run dev -- --host 127.0.0.1 --port 5173
```

**Terminal 3: comprobaciones**

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/api/noticias/
```

Luego abre `http://127.0.0.1:5173` en el navegador.

## A.12. Detener la instalación nativa

En las terminales donde están corriendo Uvicorn y Vite presiona `Ctrl+C`.

Después puedes desactivar el entorno virtual:

```bash
deactivate
```

Para volver a iniciar otro día no reinstales todo: activa el entorno virtual, verifica que MySQL esté encendido y ejecuta nuevamente Uvicorn y Vite.

## A.13. Resumen de comprobación final

La instalación se considera correctamente levantada solo si se cumplen todas estas condiciones:

```text
[OK] python, pip, node, npm, mysql y git responden a sus versiones
[OK] backend/.env existe y no se comparte
[OK] MySQL responde y echosena_db existe
[OK] schema.sql fue aplicado
[OK] seed.sql fue aplicado
[OK] conteos de entidades visibles
[OK] entorno virtual creado y requirements.txt instalado
[OK] pytest termina correctamente
[OK] uvicorn responde en el puerto 8000
[OK] frontend npm run build termina correctamente
[OK] Vite responde en el puerto 5173
[OK] noticias aparecen en el navegador
[OK] registro de Usuario funciona
[OK] login funciona
[OK] panel Administrador funciona
```
