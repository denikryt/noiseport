# Stage 3 Verification — Backend Auth Migration

## Branch

`stage-3-backend-auth-migration`

## Scope Check

Implemented only backend auth behavior required by the Stage 3 plan:

- added Django/allauth authentication backends required for username/password login under `dj-rest-auth`;
- preserved existing auth route paths and route names;
- added focused API tests for login token response, invalid login, token-authenticated `/user/`, and auth route resolution;
- fixed request logging redaction so it does not mutate `request.data` before auth serializers validate submitted passwords;
- updated registration test password to a strong value because password validation now sees the real submitted password instead of the logging-redacted value.

No frontend, formatting-only, deploy, or broad dependency changes were made in this stage.

## Commands Run

```bash
cd apiserver
uv sync --frozen
```

Result: pass.

```bash
cd apiserver
uv run python manage.py check
```

Result: pass.

```bash
cd apiserver
uv run python manage.py test apiserver.api.test_api.AuthEndpointTests -v 1
```

Result: pass, 4 tests.

```bash
cd apiserver
uv run python manage.py test -v 1
```

Result: pass, 47 tests.

```bash
python3 -m py_compile \
  apiserver/apiserver/api/serializers.py \
  apiserver/apiserver/api/throttles.py \
  apiserver/apiserver/settings.py \
  apiserver/apiserver/api/test_api.py
```

Result: pass.

```bash
git diff --check
```

Result: pass.

## Notes

During Stage 3, the first auth test showed valid login returned a password error. The cause was `LoggingThrottle` redacting `request.data` in place, so serializers received `[CENSORED]` instead of the real password. The fix copies request data before redaction. The new login tests protect this behavior.

Once request data was no longer mutated, the existing registration success test started exercising the real password validation path. The old test password was too similar to the test email, so the fixture now uses a stronger password.
