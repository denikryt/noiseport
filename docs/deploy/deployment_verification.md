# Deployment Verification

This document records deploy-revalidation status for the upgraded stack.

## Local checks run in this environment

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

## External checks required

This sandbox does not provide Docker/Podman and cannot reliably run the frontend Yarn install/build. Reviewers should run:

```sh
cp .env.example .env
docker compose build
docker compose up -d
scripts/check_frontend.sh
curl -fsS http://127.0.0.1:8000/health/
curl -I -fsS http://127.0.0.1:3001/ | head -n 1
```

## Scope

This is a deploy-mechanism check only. It does not validate real Noisebridge DNS, TLS, Caddy, systemd, vault secrets, or production database migration.
