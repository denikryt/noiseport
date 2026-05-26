# Phase 1 Verification

These checks were run while preparing the Phase 1 deploy-mechanism branch.

## Passed

```sh
python3 -m py_compile apiserver/apiserver/settings.py apiserver/apiserver/urls.py apiserver/apiserver/api/views.py apiserver/apiserver/api/tests.py
python3 -m json.tool webclient/package.json
python3 - <<'PY'
import yaml
for path in ['docker-compose.yml', 'deploy/ansible/sample_vars/noiseport.yml']:
    yaml.safe_load(open(path))
PY
git diff --check
scripts/check_ansible_smoke.sh
```

## Could not fully run in this sandbox

```sh
cd apiserver
python3 -m venv env-phase1
. env-phase1/bin/activate
python -m pip install -r requirements.txt
```

Result: failed on Python 3.13 while installing the current old dependency set, specifically `django-allauth==0.41.0`. This branch does not change dependencies; docs and Docker target Python 3.8 for the current stack.

```sh
cd webclient
yarn install --frozen-lockfile
```

Result: failed because the sandbox could not resolve `registry.yarnpkg.com`. This is an environment/network failure, not a code failure.

```sh
docker compose up --build
```

Result: not run because Docker/Podman is unavailable in this sandbox.

## Follow-up validation outside this sandbox

Run on a machine with Docker and network access:

```sh
cp .env.example .env
docker compose up --build
docker compose exec backend python manage.py check
docker compose exec backend python manage.py test
curl http://127.0.0.1:8000/health/
```
