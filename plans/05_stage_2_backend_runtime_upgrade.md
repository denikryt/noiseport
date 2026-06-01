# Stage 2 Plan — Minimal Backend Runtime Upgrade

## Problem / Goal

Create a focused backend-runtime branch that moves the main Django app to the supported backend dependency stack while keeping the branch reviewable and working.

This stage uses `upgrade-packages` only as reference/source material. It must not restore `apiserver/` wholesale from that branch. A trial wholesale restore proved unsafe because it mixed backend runtime work, auth behavior changes, test behavior changes, new required fields, and Ruff formatting.

The goal is a minimal runtime slice: install, import, check, migrate, test, start, and healthcheck for the main backend.

## Expected Behavior

From this branch:

1. `apiserver` has a clear canonical dependency workflow, using `uv` / `pyproject.toml` unless maintainers override the umbrella default.
2. Backend dependency resolution and install succeed in the target local environment.
3. Django/Python compatibility fixes required for import/startup are present.
4. `python manage.py check` succeeds.
5. Clean database migrations succeed.
6. Existing backend tests pass.
7. The backend can start and answer `/health/` or the smallest available health route.
8. No frontend, authserver, guidebook, visual tooling, deployment redesign, or Ruff-formatting changes are included.

## Architecture

Keep the existing Django app structure:

- `apiserver/apiserver/settings.py` remains the runtime settings entry point.
- `apiserver/apiserver/urls.py` remains the root URL routing file.
- `apiserver/apiserver/api/*` remains the main app behavior.
- Dependency metadata lives in `apiserver/pyproject.toml` and `apiserver/uv.lock` for this stage, unless maintainers reject the umbrella default.

This stage is stacked on `stage-1-split-map` so the split-map artifact remains available to reviewers.

## Touched Files

Expected:

apiserver/pyproject.toml
apiserver/uv.lock
apiserver/apiserver/settings.py
apiserver/apiserver/urls.py
apiserver/apiserver/api/utils.py
apiserver/apiserver/api/utils_paypal.py

Only if required by import/startup/check/migration/test compatibility:

apiserver/apiserver/asgi.py
apiserver/apiserver/wsgi.py
apiserver/manage.py
apiserver/apiserver/api/models.py
apiserver/apiserver/api/serializers.py
apiserver/apiserver/api/views.py
apiserver/apiserver/api/utils_stats.py
apiserver/apiserver/api/management/commands/generate_backups.py
apiserver/scripts/convert_card_seen.py
apiserver/scripts/embroidery_auth_update.py
apiserver/scripts/import_card_scans.py
apiserver/scripts/import_old_portal.py
apiserver/scripts/lockout_auth_update.py

Only if the runtime upgrade introduces a migration/test-database blocker that must be fixed for the current backend tests to pass:

apiserver/apiserver/api/tests.py
apiserver/apiserver/api/test_api.py

Plan and verification files:

plans/05_stage_2_backend_runtime_upgrade.md
plans/05_stage_2_backend_runtime_upgrade_verification.md

## New Files

apiserver/pyproject.toml
apiserver/uv.lock
plans/05_stage_2_backend_runtime_upgrade.md
plans/05_stage_2_backend_runtime_upgrade_verification.md

## Implementation Steps

1. Start from `stage-1-split-map` and create `stage-2-backend-runtime-upgrade`.
2. Read the Stage 1 split map and identify only Stage 2-assigned files/hunks.
3. Bring over backend dependency metadata from `upgrade-packages`. Do not bring frontend, authserver, guidebook, visual tooling, deployment, or formatting changes.
4. Set the backend target to Django 5.2 LTS if dependency resolution supports it; otherwise use the newest Django 5.x version that passes the backend runtime baseline.
5. Run `uv lock` and `uv sync --frozen` before copying broad code changes.
6. Apply Django/Python compatibility fixes one small group at a time:
   - URL routing imports/patterns required by Django 5;
   - translation imports required by Django 5;
   - `DEFAULT_AUTO_FIELD`;
   - cache backend compatibility only if used by current settings;
   - PyPDF2 API fixes only where imported by current backend code;
   - `zoneinfo`/timezone fixes only where imported by current backend code.
7. If `django-rest-auth` blocks import/startup on Django 5, add only minimum `dj-rest-auth` package/URL/settings compatibility required for startup and existing tests. Do not copy serializer/validation/response-shape changes unless the Stage 2 plan is updated first.
8. Run verification after each small group. If a failure appears, decide whether to narrow the copied hunk, fix a Stage 2 runtime issue, or move the change to Stage 3.
9. Fix migration/test-database blockers introduced by the runtime upgrade, such as missing historical tables, if they prevent the current backend test suite from running.
10. Do not accept a final Stage 2 branch with failing backend tests unless the umbrella plan is explicitly revised to make Stage 2 non-mergeable and stacked into another required fix stage.
11. Record exact verification results in `plans/05_stage_2_backend_runtime_upgrade_verification.md`.

## Tests

Required checks:

```bash
cd apiserver
uv lock
uv sync --frozen
uv run python manage.py check
uv run python manage.py migrate --noinput
uv run python manage.py test
uv run python manage.py runserver 127.0.0.1:8000
```

Then verify the backend health route manually or with `curl` if the server starts:

```bash
curl -f http://127.0.0.1:8000/health/
```

If a check fails, record the exact command, output summary, and whether the failure is introduced by this stage or belongs to a later stage. Do not hide failures by weakening tests.

## Open Questions

- Whether maintainers accept `uv` / `pyproject.toml` as canonical remains a maintainer decision, but this stage uses the umbrella default.
- If `dj-rest-auth` compatibility cannot be limited to startup while keeping current tests green, the umbrella boundary between Stage 2 and Stage 3 must be revisited before implementation continues.

## Regression and Blind-Spot Analysis

Risk: the branch accidentally includes whole-file or whole-directory changes from `upgrade-packages`.
Action: use `git diff --stat`, `git diff --name-only`, and `git add -p`; every copied hunk must map to a Stage 2 runtime reason.

Risk: auth behavior changes leak into Stage 2.
Action: include only startup-required auth package wiring; if login/registration behavior changes, either avoid the hunk or move the change to Stage 3.

Risk: dependency resolution succeeds but Django startup fails on app imports.
Action: run `uv run python manage.py check` after each compatibility group.

Risk: migrations/tests reveal schema or historical-model issues.
Action: fix blockers that prevent the existing backend test suite from running if they are introduced by the runtime upgrade; otherwise record the exact pre-existing failure.

Risk: formatting noise hides runtime changes.
Action: do not run Ruff format in this branch and do not copy formatting-only hunks from `upgrade-packages`.
