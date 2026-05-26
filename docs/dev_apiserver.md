# API Server Development Setup

This document describes the Phase 1 baseline for the current backend dependency set. It does not upgrade Django or auth packages.

## Runtime

Use Python 3.8 for the current pinned dependencies. Newer Python versions may fail to install the old dependency set. In this sandbox, Python 3.13 failed while installing `django-allauth==0.41.0`; that is a pre-existing runtime mismatch, not a Phase 1 dependency change.

## Install Dependencies

```sh
cd apiserver
python3.8 -m venv env
. env/bin/activate
python -m pip install 'pip<24' 'setuptools<58' wheel
python -m pip install -r requirements.txt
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
```

## Initialize Database

```sh
python manage.py migrate --noinput
```

Do not run `makemigrations` as part of ordinary setup.

## Checks and Tests

```sh
python manage.py check
python manage.py test
```

Or from the repository root:

```sh
scripts/check_backend.sh
```

## Running

```sh
DEBUG=true BINDALL=true python manage.py runserver 0.0.0.0:8000
```

Healthcheck:

```sh
curl http://127.0.0.1:8000/health/
```
