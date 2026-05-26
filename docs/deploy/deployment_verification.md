# Deployment Verification

This note records what deployment-related checks exist for the current Noiseport checkout, which of them were actually run, how they were run, in which environment they were run, and what results were observed.

## Environment used for the documented runs

Primary environment used for the commands below:

- OS: `Linux denchik-linux 6.8.0-101-generic x86_64`
- host Python: `Python 3.12.3`
- Docker: `28.3.2`
- Docker Compose: `v2.38.2`
- host Node: `v20.20.2`
- host Yarn: not installed

Additional disposable environment used for the Ansible smoke:

- container image: `python:3.12-slim`
- installed at runtime: `ansible-core`, `PyYAML`, `Jinja2`

## Deployment-related checks available in this repo

### Static and syntax checks

- Python bytecode compilation for backend modules via `python3 -m py_compile`
- JSON validation for `webclient/package.json`
- YAML validation for `docker-compose.yml` and `deploy/ansible/sample_vars/noiseport.yml`
- whitespace / patch hygiene via `git diff --check`

### Ansible and template checks

- local Ansible syntax + template-render smoke via `scripts/check_ansible_smoke.sh`
- local renderer inputs under `deploy/ansible/sample_vars/noiseport.yml`
- deployment templates under `deploy/ansible/templates/`

### Docker-based deploy checks

- image build via `docker compose up -d --build`
- service startup via `docker compose ps`
- backend sanity via `docker compose exec backend python manage.py check`
- backend migrations via `docker compose exec backend python manage.py migrate --noinput`
- backend healthcheck via `curl http://127.0.0.1:8000/health/`
- frontend reachability via `curl -I http://127.0.0.1:3001/`
- frontend production bundle via `docker compose exec frontend yarn build`

### Backend test suite

- Django test suite via `docker compose exec backend python manage.py test`

## Commands actually run and results

### Passed on the host directly

```sh
python3 -m py_compile apiserver/apiserver/settings.py apiserver/apiserver/urls.py apiserver/apiserver/api/views.py
python3 -m json.tool webclient/package.json >/dev/null
python3 - <<'PY'
import yaml
for path in ['docker-compose.yml', 'deploy/ansible/sample_vars/noiseport.yml']:
    yaml.safe_load(open(path))
print('OK')
PY
git diff --check
```

Observed result:

- all commands completed successfully
- no JSON/YAML parse errors
- no patch-whitespace errors

### Passed in a disposable container for Ansible smoke

```sh
docker run --rm -t \
  -v "$PWD":/work \
  -w /work \
  python:3.12-slim bash -lc '
    pip install --no-cache-dir ansible-core pyyaml jinja2 >/tmp/ansible-install.log &&
    ./scripts/check_ansible_smoke.sh
  '
```

Observed result:

- `ansible-playbook --syntax-check deploy/ansible/noiseport_local_smoke.yml` passed
- template render smoke passed
- rendered artifacts were produced under `/tmp/noiseport-ansible-smoke`
- rendered files included:
  - `noiseport.env`
  - `secrets.py`
  - `noiseport.service`
  - `noiseport-run-hourly.service`
  - `Caddyfile`

### Passed with Docker Compose in the current environment

Bootstrap command used:

```sh
cp .env.example .env
docker compose up -d --build
```

Observed result:

- backend image built successfully
- frontend image built successfully
- containers started successfully
- published ports were:
  - backend: `127.0.0.1:8000`
  - frontend: `127.0.0.1:3001`

Service status check used:

```sh
docker compose ps
```

Observed result:

- `backend`, `frontend`, and `memcached` were all `Up`

Backend sanity checks used:

```sh
docker compose exec -T backend python manage.py check
docker compose exec -T backend python manage.py migrate --noinput
curl -fsS http://127.0.0.1:8000/health/
```

Observed result:

- `manage.py check` passed with `System check identified no issues (0 silenced).`
- `manage.py migrate --noinput` completed successfully
- migrations output also reported: `Your models have changes that are not yet reflected in a migration`
- healthcheck returned:

```json
{"status":"ok","app_version":12}
```

Frontend checks used:

```sh
curl -I -fsS http://127.0.0.1:3001/ | head -n 1
docker compose exec -T frontend yarn build
```

Observed result:

- frontend HTTP check returned `HTTP/1.1 200 OK`
- `yarn build` completed successfully
- the build emitted many pre-existing ESLint and Browserslist warnings, but still produced a deployable build

### Failed in the current environment, after Docker bootstrap succeeded

Backend test suite command used:

```sh
docker compose exec -T backend python manage.py test
```

Observed result:

- test run did start inside the working Python 3.8 container
- the failure was not an environment bootstrap failure
- the run failed while creating the test database with:

```text
django.db.utils.OperationalError: no such table: auth_historicaluser
```

Interpretation:

- Docker-based deployment bootstrap works in the current environment
- the remaining blocker for `manage.py test` is an application test/schema issue in the current project baseline, not a Docker availability issue

## Checks not run in this environment

These checks were not run as part of this verification note:

- a real `infrastructure` repo deploy against an actual Noisebridge host
- a full Ansible run against a VM with `systemd` and `Caddy`
- real DNS / TLS validation
- a production database migration path beyond local SQLite

## Practical summary

What is currently verified:

- repo-level syntax and file-format sanity
- local Ansible template/syntax smoke
- Docker image build for backend and frontend
- container startup for backend, frontend, and memcached
- backend `check`, `migrate`, and `/health/`
- frontend HTTP reachability and production build generation

What is not green yet:

- `manage.py test` is still failing in the current project baseline because of missing test-schema state for `auth_historicaluser`
