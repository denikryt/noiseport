# Running the Development Setup

This document explains how to use the upgraded local baseline after the API server and web client are installed.

## Manual Local Run

Terminal 1:

```sh
cd apiserver
cp apiserver/secrets.py.example apiserver/secrets.py  # if missing
mkdir -p data
uv sync --frozen
DEBUG=true BINDALL=true uv run python manage.py migrate --run-syncdb --noinput
DEBUG=true BINDALL=true uv run python manage.py runserver 0.0.0.0:8000
```

Terminal 2:

```sh
cd webclient
REACT_APP_API_URL=http://127.0.0.1:8000 corepack yarn start:local
```

Open `http://127.0.0.1:3001/`.

## Docker Compose Local Run

From the repository root:

```sh
cp .env.example .env
docker compose up --build
```

Checks:

```sh
curl http://127.0.0.1:8000/health/
docker compose exec backend uv run python manage.py check
docker compose exec backend uv run python manage.py test
```

Reset local Docker data:

```sh
docker compose down -v
```

## Register the First Member

Open `http://127.0.0.1:3001/` and complete the signup form. The first user is granted superuser, staff, and vetted status by existing project behavior.

If you need a direct admin fallback for a local smoke test:

```sh
cd apiserver
uv sync --frozen
DEBUG=true BINDALL=true uv run python manage.py createsuperuser
```

## Periodic Commands

These commands are optional for the Phase 1 baseline and can be run manually:

```sh
cd apiserver
uv sync --frozen
DEBUG=true uv run python manage.py run_minutely
DEBUG=true uv run python manage.py run_hourly
DEBUG=true uv run python manage.py run_daily
DEBUG=true uv run python manage.py run_weekly
```

Production scheduling is an infrastructure decision outside this phase.
