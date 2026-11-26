#!/usr/bin/env bash
set -Eeuo pipefail

# Uso: MYSQL_PASSWORD=... ./database/restore.sh backups/echosena_YYYYMMDD_HHMMSS.sql
: "${MYSQL_HOST:=127.0.0.1}"
: "${MYSQL_PORT:=3306}"
: "${MYSQL_DATABASE:=echosena}"
: "${MYSQL_USER:=root}"
: "${MYSQL_PASSWORD:?Define MYSQL_PASSWORD antes de restaurar.}"
FILE="${1:?Indica el archivo .sql a restaurar.}"
[ -f "$FILE" ] || { echo "El archivo de backup no existe: $FILE" >&2; exit 1; }
if [ "${CONFIRM_RESTORE:-}" != "SI_RESTAURAR_ECHOSENA" ]; then
  echo "Restaurar reemplazará los datos actuales de $MYSQL_DATABASE."
  echo "Para confirmar: CONFIRM_RESTORE=SI_RESTAURAR_ECHOSENA $0 $FILE"
  exit 2
fi
if [ -f "$FILE.sha256" ]; then sha256sum -c "$FILE.sha256"; fi
command -v mysql >/dev/null || { echo "No se encontró mysql. Instala el cliente MySQL." >&2; exit 1; }
MYSQL_PWD="$MYSQL_PASSWORD" mysql --host="$MYSQL_HOST" --port="$MYSQL_PORT" --user="$MYSQL_USER" "$MYSQL_DATABASE" < "$FILE"
MYSQL_PWD="$MYSQL_PASSWORD" mysql --host="$MYSQL_HOST" --port="$MYSQL_PORT" --user="$MYSQL_USER" -Nse "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='${MYSQL_DATABASE}';"
echo "Restauración completada. Ejecuta la suite y el smoke E2E antes de darla por válida."
