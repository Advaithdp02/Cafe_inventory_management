#!/bin/sh

echo "Waiting for PostgreSQL..."

until pg_isready -h postgres -U postgres
do
    sleep 2
done

echo "Postgres ready."

exec uv run gunicorn \
    --workers 4 \
    --bind 0.0.0.0:5000 \
    run:app