#!/usr/bin/env bash
set -e

# wait-for-it pattern isn't needed for sqlite; keep simple
echo "Starting entrypoint.sh..."

# Run migrations (safe: will create sqlite file if missing)
python manage.py migrate --noinput

# Collect static files to /app/static
# Only necessary if you want collectstatic to run automatically; safe for dev
python manage.py collectstatic --noinput

# Exec the CMD (gunicorn by default from Dockerfile/CMD)
exec "$@"
