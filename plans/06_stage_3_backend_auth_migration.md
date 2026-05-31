# Stage 3 Plan — Backend Auth Migration

## Problem / Goal

Verify and finish the backend auth-package migration after Stage 2 moved the main backend runtime to Django 5.2 and `dj-rest-auth`.

Stage 2 included only the minimum auth wiring required for startup/check/test. Stage 3 owns the frontend-observable auth contract: login, logout, registration, current-user/session state, and password endpoints used by the current frontend.

## Expected Behavior

From this branch:

1. frontend-used auth routes keep stable URL names and response shapes where possible;
2. `/rest-auth/login/` accepts current login payloads and returns a token key;
3. `/spaceport-auth/login/` remains wired to the custom Spaceport auth serializer;
4. `/rest-auth/logout/` remains available;
5. `/registration/` creates a user/member through the current custom registration flow;
6. `/user/` returns the current authenticated-user shape when called with a token;
7. password reset/change endpoints remain wired and importable;
8. backend tests pass.

## Architecture

Keep auth behavior in the existing backend files:

- `apiserver/apiserver/urls.py` owns route names and paths;
- `apiserver/apiserver/api/serializers.py` owns custom auth serializers;
- `apiserver/apiserver/api/views.py` owns custom auth views;
- `apiserver/apiserver/api/test_api.py` owns focused API tests for frontend-facing auth behavior.

Use `upgrade-packages` only as a reference for auth-specific hunks. Do not bring frontend router changes, formatting-only changes, or unrelated serializer/model changes into this stage.

## Touched Files

apiserver/apiserver/urls.py
apiserver/apiserver/api/serializers.py
apiserver/apiserver/api/views.py
apiserver/apiserver/api/throttles.py
apiserver/apiserver/settings.py
apiserver/apiserver/api/test_api.py
plans/06_stage_3_backend_auth_migration.md
plans/06_stage_3_backend_auth_migration_verification.md

## New Files

plans/06_stage_3_backend_auth_migration.md
plans/06_stage_3_backend_auth_migration_verification.md

## Implementation Steps

1. Start from `stage-2-backend-runtime-upgrade-v2`.
2. Inspect frontend auth calls in `webclient/src` and use only those routes as the Stage 3 auth baseline.
3. Compare current Stage 2 auth files with `upgrade-packages` and identify remaining auth-only hunks.
4. Add any auth settings required for `dj-rest-auth` / allauth to preserve username/password login under Django 5.
5. Preserve request payload integrity before auth serializers run; logging/throttle code may redact copied data, but must not mutate `request.data`.
6. Preserve route paths used by the current frontend:
   - `/rest-auth/login/`
   - `/spaceport-auth/login/`
   - `/rest-auth/logout/`
   - `/registration/`
   - `/user/`
   - `/password/reset/`
   - `/password/reset/confirm/`
   - `/password/change/`
7. Add focused API tests for login token response and authenticated `/user/` response.
8. Add smoke coverage for route resolution of logout/password endpoints if no deeper behavior change is made in this stage.
9. Do not change registration validation or response semantics beyond what Stage 2 already required.
10. Run backend checks/tests and record verification.

## Tests

Required commands:

```bash
cd apiserver
uv sync --frozen
uv run python manage.py check
uv run python manage.py test -v 1
```

Targeted behavior assertions:

- valid login returns HTTP 200 and a `key` token field;
- invalid login returns an error status and does not create a token;
- token-authenticated `/user/` returns the expected username/email/member fields;
- auth route names resolve for logout/password endpoints used by the frontend;
- existing registration tests still pass.

## Open Questions

None for this stage. Broader frontend auth UI checks belong to the frontend runtime stage.

## Regression and Blind-Spot Analysis

Risk: Stage 3 silently changes frontend-visible auth response shapes.
Action: assert concrete response fields for login and `/user/`.

Risk: Stage 3 copies formatting or frontend changes from `upgrade-packages`.
Action: only edit auth route/view/serializer/test files and review `git diff --stat` before commit.

Risk: password reset/change endpoints are wired but not behavior-tested.
Action: resolve their route names in tests and leave deeper password behavior tests to a future bug/behavior change unless this stage changes those serializers.

Risk: request logging redacts password fields by mutating `request.data`, causing auth serializers to receive `[CENSORED]` instead of the submitted password.
Action: make logging redaction operate on a copy and let Stage 3 auth tests assert valid login still returns a token.
