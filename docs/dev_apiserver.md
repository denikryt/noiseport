# API Server Development Setup

This document describes the upgraded backend runtime used by the split upgrade branches.

## Runtime

Use Python 3.13 and `uv`.

## Install Dependencies

```sh
cd apiserver
uv sync --frozen
```

## Local Settings

```sh
cp apiserver/secrets.py.example apiserver/secrets.py
mkdir -p data
```

Most integration secrets can remain blank for a local baseline.

Useful environment variables:

```sh
export DEBUG=true
export BINDALL=true
export NOISEPORT_PUBLIC_HOST=noiseport.local
export NOISEPORT_API_HOST=localhost
export NOISEPORT_ALLOWED_HOSTS=localhost,127.0.0.1
export NOISEPORT_SQLITE_PATH="$PWD/data/db.sqlite3"
export NOISEPORT_MEMCACHED_LOCATION=127.0.0.1:11211
export NOISEPORT_CACHE_BACKEND=django.core.cache.backends.memcached.PyMemcacheCache
```

## Initialize Database

```sh
uv run python manage.py migrate --run-syncdb --noinput
```

Do not run `makemigrations` as part of ordinary setup.

## Checks and Tests

```sh
uv run python manage.py check
uv run python manage.py test
```

Or from the repository root:

```sh
scripts/check_backend.sh
```

## Running

```sh
DEBUG=true BINDALL=true uv run python manage.py runserver 0.0.0.0:8000
```

Healthcheck:

```sh
curl http://127.0.0.1:8000/health/
```
