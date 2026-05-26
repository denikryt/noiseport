# Noisebridge Infrastructure Changes Needed Later

This document records what the separate `infrastructure` repo needs in order to host Noiseport. Do not put secrets in this repository.

## Target

Deploy the current Noiseport checkout through Noisebridge infrastructure after the app-level baseline works locally.

Docker Compose remains local/dev bootstrap. The expected Noisebridge path is Ansible + systemd + Caddy unless infra maintainers choose containers.

## Required infra decisions

- Choose staging host/group.
- Choose production host/group.
- Approve public hostnames.
- Assign owner for first deployed instance and vault secrets.
- Decide whether first staging may use SQLite or must use a server DB immediately.
- Decide one-host path routing vs separate frontend/API hostnames.

Placeholder hostnames until infra/DNS confirms:

- `noiseport-staging.noisebridge.net`
- `noiseport.noisebridge.net`

## Likely files in `infrastructure`

```text
roles/noiseport/defaults/main.yml
roles/noiseport/tasks/main.yml
roles/noiseport/handlers/main.yml
roles/noiseport/templates/noiseport.env.j2
roles/noiseport/templates/noiseport.service.j2
roles/noiseport/templates/noiseport-run-hourly.service.j2
roles/noiseport/templates/noiseport-run-hourly.timer.j2
group_vars/<chosen-host-or-group>/noiseport.yml
group_vars/<chosen-host-or-group>/noiseport-vault.yml
site.yml
```

Caddy config should reverse-proxy the approved hostname to the local Noiseport service port.

## App contract the role should consume

- Python runtime for current dependency stack: Python 3.8.
- Backend install command: `pip install 'pip<24' 'setuptools<58' wheel && pip install -r apiserver/requirements.txt`.
- Backend migrate command: `python manage.py migrate --noinput`.
- Backend check command: `python manage.py check`.
- Backend test command: `python manage.py test`.
- Backend start command: `gunicorn apiserver.wsgi:application --bind 127.0.0.1:<port>`.
- Healthcheck: `GET /health/`.
- SQLite path configurable through `NOISEPORT_SQLITE_PATH`.
- Hostnames configurable through `NOISEPORT_PUBLIC_HOST`, `NOISEPORT_API_HOST`, `NOISEPORT_FRONTEND_HOST`, and `NOISEPORT_ALLOWED_HOSTS`.
- Static behavior configurable through `NOISEPORT_STATIC_HOST`, `NOISEPORT_STATIC_URL`, and `NOISEPORT_STATIC_ROOT`.
- Memcached location configurable through `NOISEPORT_MEMCACHED_LOCATION`.

## Secrets/env owned by infra vault

The role should create `apiserver/apiserver/secrets.py` from vault-backed values or install a local-only blank copy for staging smoke.

Required or common values:

- `DJANGO_SECRET_KEY`
- `ADMIN_RANDOM`
- `IPN_RANDOM`
- email credentials if email is enabled
- integration tokens only when those integrations are enabled

## Local Ansible smoke expectations

This app repo includes a local template-rendering smoke check:

```sh
scripts/check_ansible_smoke.sh
```

It runs Ansible syntax validation for the local smoke playbook, then renders sample env, secrets, systemd, timer, and Caddy artifacts into `/tmp/noiseport-ansible-smoke`. The renderer is intentionally local-only and uses non-secret sample vars.

Before touching a real Noisebridge host, validate deployment automation locally as far as the environment allows:

- `ansible-playbook --syntax-check` for the relevant playbook;
- render env, systemd, and Caddy templates with non-secret sample vars;
- run against localhost or a disposable VM/container if available;
- check-mode and repeat/idempotency checks where the environment supports them.

In this sandbox, Ansible syntax checks are available, but Docker/Podman/VM targets are not. Full `infrastructure` repo syntax checks may require a vault password file. If local smoke cannot run because of real-host/vault assumptions, record the blocker rather than guessing.

## Out of scope for Phase 1

- real DNS;
- real TLS;
- production database migration;
- production secrets;
- deploying to a real Noisebridge host;
- Django 5.x / PR #2 migration.
