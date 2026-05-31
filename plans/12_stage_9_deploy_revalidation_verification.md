# Stage 9 Verification — Deploy Revalidation After Upgrade Stack

## Branch

`stage-9-deploy-revalidation`

## Scope Verified

This branch integrates the Phase 1 deployment baseline into the upgraded stack and updates deployment/runtime commands for:

- backend Python 3.13 + `uv`;
- Django 5.2 runtime checks;
- React 18 / `react-scripts` 5 frontend workflow;
- Caddy/systemd template examples using `uv`;
- Docker Compose local bootstrap commands.

No product feature, auth behavior, frontend route behavior, date rendering, formatting-only cleanup, or visual-test logic is intentionally changed.

## Commands Run

```bash
python3 -m py_compile apiserver/apiserver/settings.py apiserver/apiserver/urls.py apiserver/apiserver/api/views.py
```

Result: pass.

```bash
python3 -m json.tool webclient/package.json >/dev/null
```

Result: pass.

```bash
python3 - <<'PY'
import yaml
for path in ['docker-compose.yml', 'deploy/ansible/sample_vars/noiseport.yml']:
    yaml.safe_load(open(path))
print('yaml ok')
PY
```

Result: pass.

```bash
bash -n scripts/check_backend.sh scripts/check_frontend.sh scripts/check_ansible_smoke.sh
```

Result: pass.

```bash
scripts/check_backend.sh
```

Result: pass.

Observed backend checks:

- `uv sync --frozen` passed;
- `uv run python manage.py check` passed;
- `uv run python manage.py migrate --noinput` passed;
- `uv run python manage.py test` passed with 48 tests.

```bash
scripts/check_ansible_smoke.sh
```

Result: pass.

Observed Ansible checks:

- syntax check passed;
- env, secrets, systemd, hourly service, and Caddy templates rendered to `/tmp/noiseport-ansible-smoke`.

```bash
git diff --check
```

Result: pass.

## Checks Not Run Here

Docker/Compose was not run in this sandbox because Docker/Podman is unavailable.

Frontend Yarn install/build was not rerun in this sandbox because prior frontend stages required external Yarn verification. The deploy branch keeps the same Yarn commands and documents reviewer commands.

Reviewer commands:

```bash
scripts/check_frontend.sh
cp .env.example .env
docker compose build
docker compose up -d
curl -fsS http://127.0.0.1:8000/health/
curl -I -fsS http://127.0.0.1:3001/ | head -n 1
```

## Self-Check

- Deploy baseline integrated: yes.
- Runtime commands updated from old pip/venv/Python 3.8 assumptions to `uv`/Python 3.13: yes.
- Frontend docs updated from Node 14/old React assumptions to Node 20/Yarn 1: yes.
- Backend checks/tests pass locally: yes.
- Ansible local smoke passes locally: yes.
- Docker runtime check: not available in sandbox.
- Frontend build check: external verification required.
- Secrets/local DB/cache files staged: no.
