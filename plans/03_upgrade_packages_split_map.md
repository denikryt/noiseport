# Split Map — `upgrade-packages`

## Source Branches

- Base branch: `origin/master`
- Reference/source branch: `upgrade-packages`
- Stage branch for this artifact: `stage-1-split-map`
- Comparison command: `git diff --name-status origin/master..upgrade-packages`

## Stage Assignment Summary

| Assignment | File count |
|---|---:|
| Shared/conflict — Stage 2 / Stage 7 | 61 |
| Stage 5 — frontend runtime upgrade | 19 |
| Shared/conflict — Stage 5 / Stage 6 | 15 |
| Shared/conflict — Stage 2 / Stage 3 / Stage 7 | 7 |
| Stage 4 — authserver/runtime helper upgrade | 5 |
| Rejected / out-of-scope | 5 |
| Stage 8 — frontend visual regression tooling | 5 |
| Rejected / out-of-scope unless Stage 5 proves required | 5 |
| Shared/conflict — Stage 5 / 6 / 8 | 3 |
| Stage 2 — backend runtime upgrade | 2 |
| Shared/conflict — Stage 2 / Stage 5 / Stage 8 | 1 |
| Shared/conflict — Stage 2 or later helper stage | 1 |

## Commit Reuse Map

| Commit | Message | Assignment | Reuse guidance |
|---|---|---|---|
| `e83e56a` | initialized pyproject with uv | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `b5be146` | updated to django 4.0.1 | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `7160098` | updated to django >= 5.0 | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `f7b5a6e` | updated to using zoneinfo instead of pytz | Mixed / inspect | Do not cherry-pick without reviewing files. |
| `d0b28ea` | ruff check --fix | Stage 7 or mixed | Formatting/cleanup; inspect for behavior fixes before cherry-pick. |
| `7ca7eb7` | ruff format | Stage 7 or mixed | Formatting/cleanup; inspect for behavior fixes before cherry-pick. |
| `5bdbc95` | added pymemcache to upgrade from django <= 4.0 | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `91e8413` | updated to re_path from url 3.0->4.0 | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `302a9f8` | updated to dj_rest_auth as rest_auth is deprecated | Stage 3 | Backend auth migration candidate. |
| `98006b8` | updated version bounds | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `cf5c8a3` | fixed deprecation warnings from migration | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `47e33a0` | added uv.lock | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `1f93887` | added pyproject for authserver with updated versions | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `e443b60` | ruff check --fix authserver | Stage 4 | Authserver runtime candidate. |
| `44fd3d4` | added pyproject for authserver | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `293d3bf` | added eslint config | Mixed / inspect | Do not cherry-pick without reviewing files. |
| `891267a` | fix(apiserver) fixed broken urls && removed deprecated pypdf api usage | Stage 2 | Backend runtime/dependency/compatibility candidate. |
| `049044d` | feat(webclient): puppeteer regression tests | Stage 8 | Visual tooling candidate. |
| `2c95100` | chore(webclient): upgrade jest-dom react user-event query-string serlialize-javascript | Stage 5 | Frontend runtime/router candidate. |
| `0632785` | chore(webclient): upgrade jest-dom react react-dom | Stage 5 | Frontend runtime/router candidate. |
| `84d7578` | chore(webclient): upgrade App.js Members.js to react 18 | Stage 5 | Frontend runtime/router candidate. |
| `95aa082` | chore(webclient): upgrade to React Router v6 | Stage 5 | Frontend runtime/router candidate. |
| `916e497` | chore(webclient): migrate Charts.js from moment to dayjs | Stage 6 or shared Stage 5/6 | Date migration mixed with frontend dependency churn. |
| `d949077` | fix(webclient) migration bugs from day.js fixed | Stage 6 or shared Stage 5/6 | Date migration mixed with frontend dependency churn. |
| `12368bc` | fix(webclient) include react-datetime during migration | Stage 5 | Frontend runtime/router candidate. |
| `e16dddc` | chore(update) update to react 18, react router 6.28 | Stage 5 | Frontend runtime/router candidate. |
| `331445b` | style(App.js) fix react router | Stage 5 | Frontend runtime/router candidate. |
| `6cc4740` | style(Auth.js, MangageScroll.js) fix react router | Stage 3 | Backend auth migration candidate. |
| `a78ed2d` | style(InstructorClasses.js) fix react router | Stage 5 | Frontend runtime/router candidate. |
| `2cd678a` | fix(apiserver) misc dj_rest_auth syntax errors | Stage 3 | Backend auth migration candidate. |
| `ee97b99` | fix(apiserver) removed useless imports | Mixed / inspect | Do not cherry-pick without reviewing files. |
| `dcd8e2e` | cleanup(apiserver) aligned settings with master, fixed urls | Stage 7 or mixed | Formatting/cleanup; inspect for behavior fixes before cherry-pick. |

## File / Hunk Assignment Map

| Status | File | Assignment | Notes |
|---|---|---|---|
| M | `.gitignore` | Shared/conflict — Stage 2 / Stage 5 / Stage 8 | Ignore rules are tooling-owned; apply only with owning stage. |
| M | `apiserver/apiserver/api/__init__.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/admin.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/apps.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| A | `apiserver/apiserver/api/emails/usage_bill.txt` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/fields.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| A | `apiserver/apiserver/api/management/commands/bill_trotec.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/delete_old_static.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/generate_backups.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/link_old_sessions.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/run_daily.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/run_hourly.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/run_minutely.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/management/commands/run_weekly.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/models.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/permissions.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/serializers.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/api/signals.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/test_api.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/api/tests.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/api/throttles.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_auth.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_email.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_ldap.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_mediawiki.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_paypal.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_stats.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/utils_todo.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/apiserver/api/views.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/asgi.py` | Shared/conflict — Stage 2 / Stage 7 | Backend runtime/import compatibility mixed with formatting. |
| M | `apiserver/apiserver/filters.py` | Shared/conflict — Stage 2 / Stage 7 | Backend runtime/import compatibility mixed with formatting. |
| M | `apiserver/apiserver/secrets.py.example` | Shared/conflict — Stage 2 / Stage 7 | Backend runtime/import compatibility mixed with formatting. |
| M | `apiserver/apiserver/settings.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/urls.py` | Shared/conflict — Stage 2 / Stage 3 / Stage 7 | Contains Django compatibility, auth migration, and/or formatting; split hunks. |
| M | `apiserver/apiserver/wsgi.py` | Shared/conflict — Stage 2 / Stage 7 | Backend runtime/import compatibility mixed with formatting. |
| M | `apiserver/manage.py` | Shared/conflict — Stage 2 / Stage 7 | Backend runtime/import compatibility mixed with formatting. |
| A | `apiserver/pyproject.toml` | Stage 2 — backend runtime upgrade | Dependency workflow / lockfile. |
| M | `apiserver/scripts/calc_subs_membership_length.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/clean_member_names.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/convert_card_seen.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/delete_addresses.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/delete_course_merge_into.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/delete_tool.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| A | `apiserver/scripts/delete_usagetracks.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/distinguish_paused_expired.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/embroidery_auth_update.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/export_class_report.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/export_member_addresses.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/export_member_statuses.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/gen_card_photos.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/generate_ldap_users.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/generate_storage_spaces.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/generate_users.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/get_paypal_tx.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/hammertime.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_card_scans.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_member_counts.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_missing_paypal.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_old_portal.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_paypal_txn_type.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_rabbit_group.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_signup_counts.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_six_month_plus_count.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_subs_counts.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_trotec_group.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/import_vetted_count.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/lockout_auth_update.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/sync_member_statuses.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| M | `apiserver/scripts/train_paypal_ids.py` | Shared/conflict — Stage 2 / Stage 7 | Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks. |
| A | `apiserver/uv.lock` | Stage 2 — backend runtime upgrade | Dependency workflow / lockfile. |
| M | `authserver/auth_functions.py` | Stage 4 — authserver/runtime helper upgrade | Auth helper runtime; keep separate from apiserver. |
| M | `authserver/log.py` | Stage 4 — authserver/runtime helper upgrade | Auth helper runtime; keep separate from apiserver. |
| A | `authserver/pyproject.toml` | Stage 4 — authserver/runtime helper upgrade | Auth helper runtime; keep separate from apiserver. |
| M | `authserver/server.py` | Stage 4 — authserver/runtime helper upgrade | Auth helper runtime; keep separate from apiserver. |
| A | `authserver/uv.lock` | Stage 4 — authserver/runtime helper upgrade | Auth helper runtime; keep separate from apiserver. |
| D | `guidebook/content/.obsidian/app.json` | Rejected / out-of-scope | Guidebook deletion/content changes are unrelated to dependency upgrade. |
| D | `guidebook/content/.obsidian/appearance.json` | Rejected / out-of-scope | Guidebook deletion/content changes are unrelated to dependency upgrade. |
| D | `guidebook/content/.obsidian/core-plugins.json` | Rejected / out-of-scope | Guidebook deletion/content changes are unrelated to dependency upgrade. |
| D | `guidebook/content/Member Shelves.md` | Rejected / out-of-scope | Guidebook deletion/content changes are unrelated to dependency upgrade. |
| M | `guidebook/content/Protospace Guide Book.md` | Rejected / out-of-scope | Guidebook deletion/content changes are unrelated to dependency upgrade. |
| M | `ldapserver/ldap_functions.py` | Shared/conflict — Stage 2 or later helper stage | Likely formatting/runtime import cleanup; not needed for apiserver unless proven. |
| M | `webclient/.gitignore` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| A | `webclient/e2e/README.md` | Stage 8 — frontend visual regression tooling | Puppeteer visual tooling. |
| A | `webclient/e2e/__tests__/baseline.js` | Stage 8 — frontend visual regression tooling | Puppeteer visual tooling. |
| A | `webclient/e2e/__tests__/visual-regression.test.js` | Stage 8 — frontend visual regression tooling | Puppeteer visual tooling. |
| A | `webclient/e2e/helpers.js` | Stage 8 — frontend visual regression tooling | Puppeteer visual tooling. |
| A | `webclient/e2e/jest.config.js` | Stage 8 — frontend visual regression tooling | Puppeteer visual tooling. |
| A | `webclient/package-lock.json` | Shared/conflict — Stage 5 / 6 / 8 | Generated by frontend/runtime/date/e2e changes; do not keep unless package-manager decision selects npm. |
| M | `webclient/package.json` | Shared/conflict — Stage 5 / 6 / 8 | Contains React/build/router deps, dayjs deps, and visual-test deps/scripts; split dependency hunks. |
| D | `webclient/public/bash-register.jpg` | Rejected / out-of-scope unless Stage 5 proves required | Removal is not clearly required for dependency upgrade. |
| M | `webclient/public/index.html` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Account.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/AddNewTool.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Admin.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/AdminMembers.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/AdminTransactions.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/App.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Auth.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| D | `webclient/src/Balloon.js` | Rejected / out-of-scope unless Stage 5 proves required | Removal is not clearly required for dependency upgrade. |
| M | `webclient/src/Cards.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Charts.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Classes.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Courses.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Debug.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Display.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| D | `webclient/src/Draw.js` | Rejected / out-of-scope unless Stage 5 proves required | Removal is not clearly required for dependency upgrade. |
| M | `webclient/src/Footer.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Garden.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Home.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/InstructorClasses.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/InstructorCourses.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/LoginSignup.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/ManageScroll.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Members.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Quiz.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Sign.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/Storage.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Training.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| M | `webclient/src/Transactions.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| A | `webclient/src/Usage.js` | Shared/conflict — Stage 5 / Stage 6 | Contains or is near moment/dayjs work plus frontend migration; split hunks. |
| D | `webclient/src/balloon.css` | Rejected / out-of-scope unless Stage 5 proves required | Removal is not clearly required for dependency upgrade. |
| M | `webclient/src/dark.css` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/index.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/light.css` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/src/spaceport/scene.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| D | `webclient/src/utils-balloon.js` | Rejected / out-of-scope unless Stage 5 proves required | Removal is not clearly required for dependency upgrade. |
| M | `webclient/src/utils.js` | Stage 5 — frontend runtime upgrade | React/build/router migration surface. |
| M | `webclient/yarn.lock` | Shared/conflict — Stage 5 / 6 / 8 | Generated by frontend/runtime/date/e2e changes; keep only if Yarn remains standard. |

## Shared or Conflict Files

These files must not be copied wholesale from `upgrade-packages` unless the detailed stage plan proves all hunks belong to the same stage. Use `git add -p` or equivalent selective restore.

- `.gitignore` — Shared/conflict — Stage 2 / Stage 5 / Stage 8. Ignore rules are tooling-owned; apply only with owning stage.
- `apiserver/apiserver/api/__init__.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/admin.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/apps.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/emails/usage_bill.txt` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/fields.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/bill_trotec.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/delete_old_static.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/generate_backups.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/link_old_sessions.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/run_daily.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/run_hourly.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/run_minutely.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/management/commands/run_weekly.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/models.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/permissions.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/serializers.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/api/signals.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/test_api.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/api/tests.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/api/throttles.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/api/utils_auth.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_email.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_ldap.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_mediawiki.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_paypal.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_stats.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/utils_todo.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/apiserver/api/views.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/asgi.py` — Shared/conflict — Stage 2 / Stage 7. Backend runtime/import compatibility mixed with formatting.
- `apiserver/apiserver/filters.py` — Shared/conflict — Stage 2 / Stage 7. Backend runtime/import compatibility mixed with formatting.
- `apiserver/apiserver/secrets.py.example` — Shared/conflict — Stage 2 / Stage 7. Backend runtime/import compatibility mixed with formatting.
- `apiserver/apiserver/settings.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/urls.py` — Shared/conflict — Stage 2 / Stage 3 / Stage 7. Contains Django compatibility, auth migration, and/or formatting; split hunks.
- `apiserver/apiserver/wsgi.py` — Shared/conflict — Stage 2 / Stage 7. Backend runtime/import compatibility mixed with formatting.
- `apiserver/manage.py` — Shared/conflict — Stage 2 / Stage 7. Backend runtime/import compatibility mixed with formatting.
- `apiserver/scripts/calc_subs_membership_length.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/clean_member_names.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/convert_card_seen.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/delete_addresses.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/delete_course_merge_into.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/delete_tool.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/delete_usagetracks.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/distinguish_paused_expired.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/embroidery_auth_update.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/export_class_report.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/export_member_addresses.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/export_member_statuses.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/gen_card_photos.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/generate_ldap_users.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/generate_storage_spaces.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/generate_users.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/get_paypal_tx.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/hammertime.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_card_scans.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_member_counts.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_missing_paypal.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_old_portal.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_paypal_txn_type.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_rabbit_group.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_signup_counts.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_six_month_plus_count.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_subs_counts.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_trotec_group.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/import_vetted_count.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/lockout_auth_update.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/sync_member_statuses.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `apiserver/scripts/train_paypal_ids.py` — Shared/conflict — Stage 2 / Stage 7. Mostly runtime import/zoneinfo/PyPDF compatibility plus Ruff formatting; split hunks.
- `ldapserver/ldap_functions.py` — Shared/conflict — Stage 2 or later helper stage. Likely formatting/runtime import cleanup; not needed for apiserver unless proven.
- `webclient/package-lock.json` — Shared/conflict — Stage 5 / 6 / 8. Generated by frontend/runtime/date/e2e changes; do not keep unless package-manager decision selects npm.
- `webclient/package.json` — Shared/conflict — Stage 5 / 6 / 8. Contains React/build/router deps, dayjs deps, and visual-test deps/scripts; split dependency hunks.
- `webclient/src/Admin.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/AdminMembers.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/AdminTransactions.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Cards.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Charts.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Classes.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Courses.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Display.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Garden.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Home.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/InstructorClasses.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Storage.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Training.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Transactions.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/src/Usage.js` — Shared/conflict — Stage 5 / Stage 6. Contains or is near moment/dayjs work plus frontend migration; split hunks.
- `webclient/yarn.lock` — Shared/conflict — Stage 5 / 6 / 8. Generated by frontend/runtime/date/e2e changes; keep only if Yarn remains standard.

## Rejected / Out-of-Scope Changes

- `guidebook/content/.obsidian/app.json` — Guidebook deletion/content changes are unrelated to dependency upgrade.
- `guidebook/content/.obsidian/appearance.json` — Guidebook deletion/content changes are unrelated to dependency upgrade.
- `guidebook/content/.obsidian/core-plugins.json` — Guidebook deletion/content changes are unrelated to dependency upgrade.
- `guidebook/content/Member Shelves.md` — Guidebook deletion/content changes are unrelated to dependency upgrade.
- `guidebook/content/Protospace Guide Book.md` — Guidebook deletion/content changes are unrelated to dependency upgrade.
- `webclient/public/bash-register.jpg` — Removal is not clearly required for dependency upgrade.
- `webclient/src/Balloon.js` — Removal is not clearly required for dependency upgrade.
- `webclient/src/Draw.js` — Removal is not clearly required for dependency upgrade.
- `webclient/src/balloon.css` — Removal is not clearly required for dependency upgrade.
- `webclient/src/utils-balloon.js` — Removal is not clearly required for dependency upgrade.

## Branch Stack Proposal

```text
origin/master
  -> deploy-baseline-docs                # separate existing deployment baseline PR
  -> backend-runtime-upgrade             # Stage 2
       -> backend-auth-migration         # Stage 3
  -> authserver-runtime-upgrade          # Stage 4, independent unless Stage 2 proves dependency
  -> frontend-runtime-upgrade            # Stage 5
       -> frontend-date-library-migration# Stage 6 if split from Stage 5
  -> formatting-ruff                     # Stage 7 after backend behavior branches stabilize
  -> frontend-visual-regression-tooling  # Stage 8 after frontend stabilizes
  -> deploy-revalidation                 # Stage 9 after runtime stacks land
```

## Known Conflicts and Follow-up Questions

- `apiserver/apiserver/settings.py` mixes formatting, Django runtime settings, cache backend changes, allauth middleware, and auth package changes. Split by hunk across Stage 2, Stage 3, and Stage 7.
- `apiserver/apiserver/urls.py` mixes `re_path` compatibility, auth-route changes, and formatting. Split by hunk across Stage 2, Stage 3, and Stage 7.
- `webclient/package.json`, `webclient/yarn.lock`, and `webclient/package-lock.json` mix React/build-tool, date-library, and visual-regression dependencies. Decide the package manager before Stage 5.
- Guidebook and balloon-file removals are not part of the dependency upgrade unless a later frontend stage proves they are required.
- The `uv` target should be Django 5.2 LTS if dependency resolution permits, even though the source branch currently pins Django `<5.2`.

## Verification

- The file assignment table was generated from `git diff --name-status origin/master..upgrade-packages`.
- Stage 1 does not run product tests because it changes only planning documents.
- Verification details are recorded in `plans/04_stage_1_split_map_verification.md`.

