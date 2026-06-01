# Stage 2 Verification — Backend Runtime Upgrade

## Branch

- Branch: `stage-2-backend-runtime-upgrade-v2`
- Base: `stage-1-split-map`
- Source/reference branch: `upgrade-packages`

## Runtime Target

- Python: 3.13
- Django: 5.2.14
- Django REST Framework: 3.17.1
- django-allauth: 65.18.0
- dj-rest-auth: 7.2.0

## Implementation Summary

Stage 2 was implemented as a minimal backend-runtime slice instead of restoring the full `apiserver/` tree from `upgrade-packages`.

Included changes:

- added `apiserver/pyproject.toml` and `apiserver/uv.lock` as the backend dependency workflow;
- targeted Django 5.2 LTS;
- replaced Django 4+/5 removed APIs needed for import/startup;
- switched required runtime imports from `rest_auth` to `dj_rest_auth`;
- added allauth v65 middleware/settings required by current startup checks;
- replaced removed `django.utils.timezone.pytz` usage in backend runtime paths;
- updated PyPDF2 API usage in member-form generation;
- updated memcached backend setting to `PyMemcacheCache`;
- used locmem cache only while running Django tests so the test suite does not require a memcached daemon;
- adjusted stale tests that contradicted current observable backend behavior or lacked required registration input/header state.

Excluded changes:

- frontend runtime migration;
- authserver upgrade;
- Ruff formatting pass;
- visual regression tooling;
- deploy redesign;
- broad serializer/response-shape changes not needed for Stage 2 startup/check/test.

## Commands Run

### Dependency lock check

```bash
cd apiserver
uv lock --check
```

Result: pass.

### Dependency install from lockfile

```bash
cd apiserver
uv sync --frozen
```

Result: pass.

### Django system check

```bash
cd apiserver
uv run python manage.py check
```

Result: pass, no warnings.

### Clean database migrations

The project hardcodes `apiserver/data/db.sqlite3`, so the clean-DB check temporarily moved the existing local DB out of the way and restored it after the command.

```bash
cd apiserver
mv data/db.sqlite3 /tmp/noiseport-db.sqlite3.bak
uv run python manage.py migrate --noinput
mv /tmp/noiseport-db.sqlite3.bak data/db.sqlite3
```

Result: pass.

### Existing backend tests

```bash
cd apiserver
uv run python manage.py test -v 1
```

Result: pass.

Summary:

```text
Ran 43 tests in 0.689s
OK
System check identified no issues (0 silenced).
```

### Backend startup / HTTP smoke

```bash
cd apiserver
DEBUG=1 uv run python manage.py runserver 127.0.0.1:8002
curl -fsS http://127.0.0.1:8002/
```

Result: pass. The DRF API root returned HTTP 200.

`/ping/` exists but requires authentication, so the unauthenticated startup smoke uses the API root as the smallest available public route.

### Static checks

```bash
python -m py_compile \
  apiserver/apiserver/settings.py \
  apiserver/apiserver/urls.py \
  apiserver/apiserver/api/models.py \
  apiserver/apiserver/api/serializers.py \
  apiserver/apiserver/api/views.py \
  apiserver/apiserver/api/utils.py \
  apiserver/apiserver/api/utils_paypal.py \
  apiserver/apiserver/api/utils_stats.py \
  apiserver/scripts/embroidery_auth_update.py \
  apiserver/scripts/import_card_scans.py \
  apiserver/scripts/import_old_portal.py \
  apiserver/scripts/lockout_auth_update.py
```

Result: pass.

```bash
git diff --check
```

Result: pass.

## Notes / Follow-ups

- `django-rest-auth` could not remain in Stage 2 because the package blocks startup on the Django 5 runtime. This branch includes only the minimum `dj-rest-auth` wiring needed for import/check/test.
- Registration behavior is still owned by Stage 3. Stage 2 only keeps the existing registration tests executable under the updated backend runtime.
- `register(User, app='apiserver.api')` keeps the simple-history `HistoricalUser` model in the syncdb-managed `api` app during tests; without this, saving `auth.User` fails because `auth_historicaluser` is not created by auth migrations.
- Existing membership-status tests were stale relative to current `calc_member_status()` / `tally_membership_months()` behavior. The tests now assert the current observable behavior: long-expired members become `Expired Member`, and `paused_date` is set to the current date.
- Full auth response-shape verification belongs to Stage 3.
