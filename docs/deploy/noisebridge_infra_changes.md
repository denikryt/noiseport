# Noisebridge Infrastructure Changes

This document records the changes needed later in the separate `infrastructure` repo to deploy the upgraded Noiseport stack.

Scope:

- target infra repo: `infrastructure`;
- deployment model: `systemd` + `gunicorn` + `memcached` + `Caddy`;
- backend runtime: Python 3.13 with `uv`;
- frontend assets/build strategy is an infra decision;
- Docker Compose remains local/dev bootstrap only.

Do not put secrets in this repository.

## Required infrastructure decisions

- staging host/group;
- production host/group;
- public hostname;
- first real database backend before real users/data;
- owner for vault secrets and first deployed instance.

Placeholder hostname used by sample vars:

```text
noiseport-staging.noisebridge.net
```

## Files likely needed in `infrastructure`

Add a Noiseport role:

```text
roles/noiseport/defaults/main.yml
roles/noiseport/handlers/main.yml
roles/noiseport/tasks/main.yml
roles/noiseport/templates/noiseport.env.j2
roles/noiseport/templates/noiseport.secrets.py.j2
roles/noiseport/templates/noiseport.service.j2
roles/noiseport/templates/noiseport-run-hourly.service.j2
roles/noiseport/templates/noiseport-run-hourly.timer.j2
```

Add host/group vars:

```text
group_vars/<chosen_host_or_group>/noiseport.yml
group_vars/<chosen_host_or_group>/noiseport-vault.yml
```

Edit:

```text
site.yml
templates/caddy/<chosen_host_or_group>/Caddyfile.j2
```

## Runtime contract

The infra role should install or provide:

```text
python3.13
uv
git
build-essential
libffi-dev
libjpeg-dev
zlib1g-dev
memcached
caddy
```

Backend install/start commands:

```sh
cd /srv/noiseport/current/apiserver
uv sync --frozen
uv run python manage.py migrate --run-syncdb --noinput
uv run gunicorn apiserver.wsgi:application --bind 127.0.0.1:8000
```

Periodic commands, if enabled by systemd timers:

```sh
uv run python manage.py run_minutely
uv run python manage.py run_hourly
uv run python manage.py run_daily
uv run python manage.py run_weekly
```

## Env and secrets

Use `deploy/ansible/templates/noiseport.env.j2` and `deploy/ansible/templates/noiseport.secrets.py.j2` as app-side examples. Real values belong in infra vars/vault.

Required non-secret settings include:

```text
DEBUG
BINDALL
NOISEPORT_PUBLIC_HOST
NOISEPORT_API_HOST
NOISEPORT_FRONTEND_HOST
NOISEPORT_ALLOWED_HOSTS
NOISEPORT_SQLITE_PATH
NOISEPORT_STATIC_ROOT
NOISEPORT_MEMCACHED_LOCATION
NOISEPORT_CACHE_BACKEND
NOISEPORT_DEFAULT_FROM_EMAIL
```

Required secret values include at least:

```text
DJANGO_SECRET_KEY
ADMIN_RANDOM
IPN_RANDOM
```

Other integration secrets can remain blank for first smoke staging unless the corresponding integration is enabled.

## Caddy

Caddy should proxy the chosen public hostname to the Noiseport backend bind address, for example:

```text
noiseport-staging.noisebridge.net {
    reverse_proxy 127.0.0.1:8000
}
```

## Local preflight

Before touching a real host, run the local template smoke from this repo:

```sh
scripts/check_ansible_smoke.sh
```

This validates syntax and template rendering only. It does not prove real host readiness, DNS, TLS, systemd behavior, vault access, or production database behavior.
