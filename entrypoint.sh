#!/usr/bin/env bash
set -euo pipefail

# Подготовка env
export PGPASSWORD="${DB_PASS:-}"

# Ждём Postgres
echo "Waiting for Postgres at ${DB_HOST:-}:${DB_PORT:-5432}..."
RETRIES=60
COUNT=0
until pg_isready -h "${DB_HOST:-db}" -p "${DB_PORT:-5432}" -U "${DB_USER:-postgres}" >/dev/null 2>&1; do
  COUNT=$((COUNT+1))
  if [ $COUNT -ge $RETRIES ]; then
    echo "Postgres is still unavailable after ${RETRIES} seconds. Exiting."
    exit 1
  fi
  sleep 1
done
echo "Postgres is available."

# Миграции alembic
echo "Running alembic migrations..."
alembic upgrade head

# Тестовые данные
if [ -f /app/test_data.sql ]; then
  echo "Loading test data from /app/test_data.sql..."
  psql -h "${DB_HOST:-db}" -p "${DB_PORT:-5432}" -U "${DB_USER:-postgres}" -d "${DB_NAME:-incident_db}" -f /app/test_data.sql || true
fi

# Запуск
echo "Starting uvicorn..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
