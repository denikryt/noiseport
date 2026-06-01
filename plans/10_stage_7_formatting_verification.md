# Stage 7 Verification — Backend Formatting

## Branch

`stage-7-formatting`

## Scope Verified

This branch applies Ruff formatting only to backend-side Python code:

- `apiserver/**/*.py`
- `authserver/**/*.py`

It does not intentionally change dependency versions, settings semantics, URLs, serializers, models, migrations, frontend files, deployment files, or runtime behavior.

## Commands Run

```bash
ruff format apiserver authserver
```

Result: pass. Ruff reformatted 67 files and left 1 file unchanged.

```bash
ruff format --check apiserver authserver
```

Result: pass. All files are formatted.

```bash
cd apiserver
uv sync --frozen
```

Result: pass.

```bash
cp apiserver/secrets.py.example apiserver/secrets.py
cd apiserver
uv run python manage.py check
```

Result: pass. Django system check identified no issues.

```bash
cd apiserver
uv run python manage.py test
```

Result: pass. 47 tests passed.

```bash
cd authserver
uv sync --frozen
```

Result: pass.

```bash
cd authserver
uv run python -m py_compile server.py auth_functions.py log.py
```

Result: pass.

```bash
git diff --check
```

Result: pass.

## Notes

`apiserver/apiserver/secrets.py` was temporarily copied from `secrets.py.example` only to run Django checks/tests. It was removed before staging and is not part of this branch.

## Self-Check

- Formatting-only target preserved: yes.
- Backend tests pass after formatting: yes.
- Authserver compile/import-adjacent smoke passes after formatting: yes.
- Frontend files changed: no.
- Dependency files changed: no.
- Deployment files changed: no.
- Secrets or local data staged: no.
