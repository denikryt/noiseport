# Stage 7 Plan — Backend Formatting

## Problem / Goal

Apply formatting-only cleanup after the backend runtime, auth migration, and authserver runtime branches are working.

The broad `upgrade-packages` branch includes behavior changes mixed with Ruff formatting. This stage isolates formatting so maintainers can review behavior-changing branches without formatting noise.

## Expected Behavior

After this stage:

- backend/authserver source formatting is consistent with Ruff's formatter;
- no dependency versions, settings, URLs, serializers, models, migrations, frontend files, or runtime behavior are intentionally changed;
- backend checks/tests still pass on the same runtime as Stage 4;
- authserver compile/import smoke still passes;
- the branch diff is formatting-only plus this plan and verification note.

## Architecture

This stage is based on `stage-4-authserver-runtime-upgrade`, not the frontend branches. It formats Python code in backend-side projects only.

Use `ruff format` as the formatter. Do not run import-sorting or lint-fix commands in this stage unless a separate plan explicitly adds them, because import sorting can create review noise and may affect modules with import-time side effects.

## Touched Files

Expected Python formatting targets:

- `apiserver/**/*.py`
- `authserver/**/*.py`

Plan/verification files:

- `plans/10_stage_7_formatting.md`
- `plans/10_stage_7_formatting_verification.md`

## New Files

- `plans/10_stage_7_formatting.md`
- `plans/10_stage_7_formatting_verification.md`

## Implementation Steps

1. Start from `stage-4-authserver-runtime-upgrade`.
2. Run `ruff format apiserver authserver`.
3. Inspect the diff for non-formatting changes.
4. Do not copy files or hunks from `upgrade-packages`; this stage uses the formatter on the current branch.
5. Run backend and authserver verification checks.
6. Record exact command results.

## Tests

Required checks:

- `ruff format --check apiserver authserver` passes;
- `cd apiserver && uv sync --frozen` passes;
- `cd apiserver && uv run python manage.py check` passes;
- `cd apiserver && uv run python manage.py test` passes;
- `cd authserver && uv sync --frozen` passes;
- `cd authserver && uv run python -m py_compile server.py auth_functions.py log.py` passes;
- `git diff --check` passes.

If a full backend test cannot run in the local environment, record the exact blocker and do not claim the branch is merge-ready.

## Open Questions

- Should import sorting be a separate later branch, or should maintainers skip it unless needed?
