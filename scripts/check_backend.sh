#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../apiserver"

if [ ! -f apiserver/secrets.py ]; then
  cp apiserver/secrets.py.example apiserver/secrets.py
fi

mkdir -p data
python manage.py check
python manage.py migrate --noinput
python manage.py test
