#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../apiserver"

if [ ! -f apiserver/secrets.py ]; then
  cp apiserver/secrets.py.example apiserver/secrets.py
fi

mkdir -p data
uv sync --frozen
uv run python manage.py check
uv run python manage.py migrate --run-syncdb --noinput
uv run python manage.py test
