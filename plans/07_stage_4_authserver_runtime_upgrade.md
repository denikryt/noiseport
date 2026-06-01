# Stage 4 Plan — Authserver Runtime Upgrade

## Problem / Goal

Upgrade the separate `authserver/` helper service enough that it has a current, reproducible dependency workflow without mixing in backend, frontend, formatting-only, or deploy changes.

This stage implements Stage 4 from the umbrella plan. It treats `authserver` as an optional helper service and keeps its runtime work isolated from the main Django backend.

## Expected Behavior

From this branch:

1. `authserver` dependencies can be installed with the selected modern workflow;
2. existing `requirements.txt` remains available unless maintainers later remove it;
3. `authserver` modules compile/import under the configured runtime;
4. the Flask app can be imported without starting a server;
5. the documented setup command points to the current authserver dependency workflow;
6. no `apiserver`, `webclient`, formatting-only, or visual tooling changes are made.

## Architecture

Keep the existing authserver shape:

- `authserver/server.py` owns Flask routes;
- `authserver/auth_functions.py` owns wiki/Discourse helper operations;
- `authserver/log.py` owns logging setup;
- `authserver/secrets.py.example` remains the local secrets template;
- `authserver/pyproject.toml` / `authserver/uv.lock` provide the modern dependency workflow.

Use `upgrade-packages` only as a reference for authserver dependency metadata. Do not copy broad Ruff-format rewrites of `auth_functions.py`, `log.py`, or `server.py` unless a runtime check proves a code change is required.

## Touched Files

authserver/README.md
authserver/pyproject.toml
authserver/uv.lock
plans/07_stage_4_authserver_runtime_upgrade.md
plans/07_stage_4_authserver_runtime_upgrade_verification.md

## New Files

authserver/pyproject.toml
authserver/uv.lock
plans/07_stage_4_authserver_runtime_upgrade.md
plans/07_stage_4_authserver_runtime_upgrade_verification.md

## Implementation Steps

1. Start from `stage-3-backend-auth-migration`.
2. Inspect `authserver/requirements.txt`, `authserver/README.md`, and the authserver files in `upgrade-packages`.
3. Add only authserver dependency metadata needed for `uv` installation.
4. Keep existing `requirements.txt` unchanged for transition compatibility.
5. Update `authserver/README.md` with short current setup and smoke-check commands.
6. Copy `authserver/secrets.py.example` to a temporary local `authserver/secrets.py` only for verification; do not commit secrets.
7. Run `uv sync --frozen`, compile/import smoke, and record results.
8. If imports fail because code changes are required for the upgraded Flask stack, stop and update this plan before editing runtime code.

## Tests

Required commands:

```bash
cd authserver
uv sync --frozen
uv run python -m py_compile server.py auth_functions.py log.py
cp secrets.py.example secrets.py
uv run python - <<'PY'
import server
print(server.app.name)
PY
rm -f secrets.py
```

Expected results:

- dependencies install;
- modules compile;
- Flask app import succeeds;
- no secrets file remains after verification.

## Open Questions

None for this stage. Removing `requirements.txt` or standardizing all services on `uv` is a later maintainer decision.

## Regression and Blind-Spot Analysis

Risk: Copying the `upgrade-packages` authserver code would mix formatting and behavior changes into this dependency stage.
Action: add dependency metadata and docs only unless verification proves a runtime code fix is required.

Risk: Import smoke may hit real wiki/Discourse/network behavior.
Action: import only the Flask module with empty sample secrets and do not call external-effect endpoints.

Risk: A committed `authserver/secrets.py` would leak local config.
Action: create it only during verification and remove it before commit.
