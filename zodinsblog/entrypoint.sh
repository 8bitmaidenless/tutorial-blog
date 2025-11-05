#!/bin/bash

echo "Awaiting PostgreSQL connection..."

while ! nc -z db 5432; do
    sleep 0.1
done

echo "PostgreSQL ready!"

python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec gunicorn zodinsblog.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 120 \
    --access-logfile '-' \
    --error-logfile '-'

