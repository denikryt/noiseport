# Deployment Verification

This document records the local deploy-revalidation commands for the upgraded stack.

## Verified status

The current `upgrade/stage-9-deploy-revalidation` branch has been verified with host-level checks and Docker Compose.

Verified successfully:

- backend dependency install, Django system check, migrations, and test suite;
- authserver dependency install, Python compile, and import smoke;
- frontend dependency install and production build;
- local Ansible smoke;
- Docker Compose build/start;
- backend check/migrate/test inside the backend container;
- backend `/health/` endpoint;
- frontend HTTP response on port `3001`.

## Host-level backend verification

From `apiserver/`:

```sh
uv sync --frozen
uv run python manage.py check
uv run python manage.py migrate --noinput
uv run python manage.py test
```

Expected result: all commands pass; the current test suite runs 48 tests.

## Host-level frontend verification

From `webclient/`:

```sh
corepack yarn install --frozen-lockfile
corepack yarn build
```

Expected result: build completes with exit code `0`. ESLint warnings are currently expected and do not fail the build.

## Local Ansible smoke

From the repository root:

```sh
python3 -m py_compile apiserver/apiserver/settings.py apiserver/apiserver/urls.py apiserver/apiserver/api/views.py
python3 -m json.tool webclient/package.json >/dev/null
python3 - <<'PY'
import yaml
for path in ['docker-compose.yml', 'deploy/ansible/sample_vars/noiseport.yml']:
    yaml.safe_load(open(path))
print('OK')
PY
bash -n scripts/check_backend.sh scripts/check_frontend.sh scripts/check_ansible_smoke.sh
scripts/check_backend.sh
scripts/check_ansible_smoke.sh
git diff --check
```

Expected result for this stage: all commands above pass where local dependencies are available.


## Docker Compose verification

Create the local env file first. Docker Compose requires it because `docker-compose.yml` uses `env_file: .env`.

```sh
cp .env.example .env
docker compose build
docker compose up -d
```

Run backend checks inside the backend container with `uv run`:

```sh
docker compose exec -T backend uv run python manage.py check
docker compose exec -T backend uv run python manage.py migrate --noinput
```

Run the test suite with production-like registration settings. The Compose dev service sets `DEBUG=true` and `BINDALL=true` for local interactive use; those settings intentionally allow registration from non-Protospace IPs and would invalidate the wrong-IP registration test.

```sh
docker compose exec -T \
  -e DEBUG=false \
  -e BINDALL=false \
  -e NOISEPORT_ALLOWED_HOSTS=localhost,127.0.0.1,testserver \
  backend \
  uv run python manage.py test
```

Expected result: 48 tests pass.

Verify the running services:

```sh
>>>>>>> 37f0e938d (Trim deploy verification docs)
curl -fsS http://127.0.0.1:8000/health/
curl -I -fsS http://127.0.0.1:3001/ | head -n 1
```

## Scope

This is a deploy-mechanism check only. It does not validate real Noisebridge DNS, TLS, Caddy, systemd, vault secrets, or production database migration.
