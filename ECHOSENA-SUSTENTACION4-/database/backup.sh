#!/usr/bin/env bash
set -Eeuo pipefail

# Uso: ./database/backup.sh [directorio_salida]
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="${1:-$ROOT_DIR/backups}"
mkdir -p "$OUT_DIR"

: "${MYSQL_HOST:=127.0.0.1}"
: "${MYSQL_PORT:=3306}"
: "${MYSQL_DATABASE:=echosena}"
: "${MYSQL_USER:=root}"
: "${MYSQL_PASSWORD:?Define MYSQL_PASSWORD antes de ejecutar el backup.}"

command -v mysqldump >/dev/null || { echo "No se encontró mysqldump. Instala el cliente MySQL." >&2; exit 1; }
STAMP="$(date +%Y%m%d_%H%M%S)"
TARGET="$OUT_DIR/echosena_${STAMP}.sql"
MYSQL_PWD="$MYSQL_PASSWORD" mysqldump --host="$MYSQL_HOST" --port="$MYSQL_PORT" --user="$MYSQL_USER" --single-transaction --routines --triggers --events --set-gtid-purged=OFF "$MYSQL_DATABASE" > "$TARGET"
test -s "$TARGET"
sha256sum "$TARGET" > "$TARGET.sha256"
echo "Backup creado: $TARGET"
echo "Verificación: $(cat "$TARGET.sha256")"
