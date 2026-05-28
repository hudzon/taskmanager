#!/bin/bash
set -e

MAX_RETRIES=3
RETRY_DELAY=1

echo "Waiting for database host 'db' to be resolvable..."
count=0
# Ожидаем, пока DNS сможет разрешить имя "db"
until getent hosts db > /dev/null 2>&1; do
  count=$((count + 1))
  if [ $count -ge $MAX_RETRIES ]; then
    echo "ERROR: Host 'db' not resolvable after $((MAX_RETRIES * RETRY_DELAY)) seconds. Exiting."
    exit 1
  fi

  echo "DNS not ready yet, sleeping..."
  sleep $RETRY_DELAY
done

echo "Waiting for PostgreSQL to be ready..."
# Ожидаем, пока порт 5432 не откроется
count=0
until nc -z db 5432; do
    count=$((count + 1))
    if [ $count -ge $MAX_RETRIES ]; then
      echo "ERROR: PostgreSQL port not available after $((MAX_RETRIES * RETRY_DELAY)) seconds. Exiting."
      exit 1
    fi

  echo "Postgres is unavailable - sleeping"
  sleep $RETRY_DELAY
done

echo "Applying database migrations..."
python manage.py migrate --noinput

if [ "$DJANGO_SUPERUSER_USERNAME" ] && [ "$DJANGO_SUPERUSER_PASSWORD" ] && [ "$DJANGO_SUPERUSER_EMAIL" ]; then
    echo "Creating superuser..."
    python manage.py createsuperuser --noinput || true
fi

echo "Setting up OAuth2 application..."
python manage.py create_oauth_app

exec "$@"