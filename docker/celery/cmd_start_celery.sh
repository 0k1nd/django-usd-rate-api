#!/bin/sh
set -e

if [ ! -x /opt/venv/bin/python ]; then
  uv sync --locked
fi

exec uv run celery -A config.supervisor.celery worker -l info