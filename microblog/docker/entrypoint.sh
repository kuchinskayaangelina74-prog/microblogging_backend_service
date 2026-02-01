#!/bin/sh
set -e

if [ "$1" = "alembic" ] || [ "$1" = "pytest" ] || [ "$1" = "bash" ]; then
    exec "$@"
fi

alembic upgrade head
exec uvicorn app.main:app --host 0.0.0.0 --port 8000

