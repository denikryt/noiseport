# Stage 4 Verification — Authserver Runtime Upgrade

## Branch

`stage-4-authserver-runtime-upgrade`

## Scope Check

Implemented only authserver runtime/dependency workflow changes:

- added `authserver/pyproject.toml`;
- added `authserver/uv.lock`;
- updated `authserver/README.md` with `uv` setup and smoke-check commands;
- kept `authserver/requirements.txt` unchanged for transition compatibility;
- did not copy broad formatted rewrites of `authserver/auth_functions.py`, `authserver/log.py`, or `authserver/server.py` from `upgrade-packages`.

No `apiserver`, `webclient`, deploy, formatting-only, or visual tooling changes were made.

## Commands Run

```bash
cd authserver
uv lock
uv lock --check
```

Result: pass.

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
cd authserver
cp secrets.py.example secrets.py
uv run python - <<'PY'
import server
print(server.app.name)
PY
rm -f secrets.py
```

Result: pass. Output included `server`.

```bash
git diff --check
```

Result: pass.

## Notes

The first `uv sync --frozen` attempt failed because the sandbox temporarily could not resolve PyPI wheel hosts. A later retry succeeded without code changes.
