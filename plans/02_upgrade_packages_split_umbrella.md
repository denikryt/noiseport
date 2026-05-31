# Umbrella Plan — Split `upgrade-packages` into Reviewable Working Branches

## Problem / Goal

Bring Noiseport onto a supported backend/frontend dependency stack while keeping each mergeable branch reviewable and working.

The existing `upgrade-packages` branch contains useful upgrade work, but it mixes backend dependency changes, Django compatibility fixes, auth migration, frontend migration, formatting, visual regression tooling, and lockfile churn in one large diff. Use it as a source/reference branch, not as a branch to merge directly.

The goal of this umbrella plan is to define the sequence of smaller plans/branches. Each stage should have its own detailed plan before implementation.

## Expected Behavior

At the end of the full upgrade sequence:

1. backend dependencies install using the selected supported dependency workflow;
2. Django/DRF/allauth/dj-rest-auth stack starts and passes backend checks;
3. existing backend behavior changed by the upgrade is covered by focused regression tests or documented smoke checks;
4. frontend dependencies install and production build succeeds;
5. React/Router migration does not break the login/registration baseline;
6. Docker/deploy baseline still starts the project after the runtime upgrade;
7. large formatting/tooling changes are separated from behavior changes;
8. maintainers can review each PR without reading unrelated changes.

A branch is mergeable only if it leaves the project in a known working state for the behavior it touches. Temporary broken commits are acceptable inside a branch, but not as the final PR state.

## Architecture

Keep the existing project boundaries:

- `apiserver/` owns Django/DRF backend behavior;
- `authserver/` owns the separate auth helper service;
- `webclient/` owns the React frontend;
- deploy baseline files own local Docker/deployment verification and should remain separate from runtime modernization;
- `upgrade-packages` remains a reference/source branch.

Use stacked branches where a later change depends on an earlier change. Use independent branches only when the change can merge to `master` without depending on another open PR.

Recommended stack:

```text
master
  -> deploy-baseline                              # already separate
  -> backend-runtime-upgrade                      # supported backend stack
       -> backend-auth-migration                  # dj-rest-auth/allauth behavior
  -> frontend-runtime-upgrade                     # React/Router/build stack
       -> frontend-date-library-migration         # moment -> dayjs, if not kept with frontend
  -> formatting-ruff                              # formatting only, after behavior PRs
  -> frontend-visual-regression-tooling           # Puppeteer tooling, after frontend stabilizes
```


## Stage Boundary Rules

Each stage has one primary responsibility. Detailed stage plans must preserve these boundaries so work does not smear across branches.

Rules:

- backend runtime work must not include frontend migration, Ruff formatting, visual tooling, or deployment redesign;
- backend runtime work must not copy whole directories from `upgrade-packages`; every copied file or hunk must be justified by install, import, startup, migration, or current-test compatibility;
- backend auth migration must not include broad dependency cleanup except what is required by auth packages;
- authserver work must stay separate unless apiserver cannot run without it;
- frontend runtime work must not include backend compatibility fixes except a documented API contract adjustment required by the frontend;
- date/time migration must only change date-library usage and user-visible date behavior;
- formatting must be formatting-only and must not carry behavior changes;
- visual regression tooling must not be bundled into runtime migration branches;
- deploy revalidation must only update deployment commands/config that actually changed after runtime upgrades.

No gaps rule:

- if a change from `upgrade-packages` does not clearly belong to a stage, Stage 1 must classify it before implementation begins;
- if a detailed stage plan discovers an unassigned required change, stop and update the umbrella/stage boundary before implementing it;
- every copied hunk from `upgrade-packages` must be assigned to exactly one stage or explicitly rejected as out of scope.

## Touched Files

This umbrella plan does not implement code changes directly. Detailed stage plans will list exact files.

Likely areas by stage:

- `apiserver/requirements.txt`
- `apiserver/pyproject.toml`
- `apiserver/uv.lock`
- `apiserver/apiserver/settings.py`
- `apiserver/apiserver/urls.py`
- `apiserver/apiserver/api/tests.py`
- `apiserver/apiserver/api/test_api.py`
- `authserver/requirements.txt`
- `authserver/pyproject.toml`
- `authserver/uv.lock`
- `webclient/package.json`
- `webclient/yarn.lock`
- `webclient/package-lock.json`
- `webclient/src/App.js`
- `webclient/src/index.js`
- `webclient/src/Auth.js`
- `webclient/src/LoginSignup.js`
- `webclient/src/*`
- `docs/*`
- Docker/deploy baseline files only when a runtime change requires updated commands or env vars.

## New Files

- `plans/02_upgrade_packages_split_umbrella.md`

Future stage plans should use separate files, for example:

- `plans/03_upgrade_packages_split_map.md`
- `plans/04_backend_runtime_upgrade.md`
- `plans/05_backend_auth_migration.md`
- `plans/06_frontend_runtime_upgrade.md`
- `plans/07_formatting_and_tooling.md`

## Implementation Stages

### Stage 0 — Keep deployment baseline separate

Do not combine deployment setup with the dependency upgrade work.

Implementation direction:

- keep the deploy baseline PR focused on running the current checkout;
- after each runtime-upgrade stage, rerun the deploy baseline checks;
- update deploy settings only when a runtime command, env var, port, or healthcheck actually changes.

Result: deployment work remains useful as the safety harness for later upgrades.

### Stage 1 — Inventory and split map for `upgrade-packages`

Create a split map artifact before moving code. This stage is analysis only: it does not copy production code into new upgrade branches.

Required artifact:

- `plans/03_upgrade_packages_split_map.md`

The split map must become the working input for all later stage plans. It must show what can be reused from `upgrade-packages`, where each change belongs, and what should not be carried forward.

Implementation direction:

- compare `master..upgrade-packages` by commit, directory, and file group;
- classify changes into backend dependencies, Django compatibility, auth migration, authserver, frontend runtime, date-library migration, formatting, visual tooling, deployment revalidation, docs, and out-of-scope/skip;
- list files touched by `upgrade-packages` and assign each file to one primary stage or explicitly mark it as shared/conflict;
- for shared/conflict files, describe which hunks belong to which stage before any code is moved;
- identify which existing commits are clean enough to cherry-pick and which files/hunks need selective restore with `git restore --source upgrade-packages -- <path>` plus `git add -p`;
- record known conflicts with `deploy-baseline` and current `master`;
- record the intended base branch for each later stage and whether the stage should be independent or stacked.

Minimum split-map sections:

- `Source Branches`
- `Stage Assignment Summary`
- `Commit Reuse Map`
- `File / Hunk Assignment Map`
- `Shared or Conflict Files`
- `Rejected / Out-of-Scope Changes`
- `Branch Stack Proposal`
- `Known Conflicts and Follow-up Questions`

Result: later stage plans can start from an explicit map instead of rediscovering the large branch. No code is moved until this artifact exists.

### Stage 2 — Backend runtime upgrade branch

Create the smallest backend branch that installs, migrates, tests, and starts the main Django app on a supported backend stack.

This stage must not restore `apiserver/` wholesale from `upgrade-packages`. The failed trial showed that wholesale restore mixes runtime upgrade, auth behavior migration, test behavior changes, new required fields, and Ruff formatting. Stage 2 must instead copy only the hunks required for backend runtime compatibility.

Implementation direction:

- use the Stage 1 split map before moving code;
- create the backend dependency workflow for this branch, using the umbrella default of `uv` / `pyproject.toml` unless maintainers choose otherwise;
- bring over only backend dependency metadata and Django/Python compatibility fixes needed for install/import/startup;
- handle removed Django APIs such as URL routing and translation imports;
- handle required settings changes such as default auto field and cache backend only if used by the current settings;
- include PyPDF2 / timezone compatibility only where current backend imports or checks require it;
- if `django-rest-auth` cannot import or start on the selected Django version, include only the minimum `dj-rest-auth` package/URL/settings compatibility required to preserve the current app startup and existing auth tests;
- do not bring auth behavior changes such as changed serializers, required profile fields, response-shape changes, or frontend auth assumptions;
- do not bring frontend, authserver, guidebook, visual tooling, deployment redesign, or Ruff formatting.

Working-state requirement:

- backend dependency resolution succeeds;
- backend install succeeds;
- `python manage.py check` succeeds;
- migrations run on a clean DB;
- existing backend tests pass;
- backend starts and `/health/` or the smallest available health route responds.

Failure handling:

- migration/test-database failures that block the backend test suite, such as missing historical tables, are Stage 2 blockers if introduced by the runtime upgrade;
- auth endpoint behavior changes discovered in Stage 2 must either be avoided by not copying the behavior-changing hunk, or moved to Stage 3;
- a failing Stage 2 branch is not mergeable as the backend runtime PR. Record blockers, narrow the copied hunks, and retry.

Result: supported backend runtime without unrelated auth behavior, frontend, deployment, or formatting changes.

### Stage 3 — Backend auth migration branch

Move auth behavior migration into its own branch on top of the backend runtime upgrade.

Implementation direction:

- bring over any remaining `django-rest-auth` -> `dj-rest-auth` behavior changes not required for Stage 2 startup;
- bring over required `django-allauth` settings and middleware changes not already needed by Stage 2;
- verify URL names, serializers, validation rules, required fields, and response shapes used by the frontend;
- preserve current frontend-observable auth behavior unless the stage plan explicitly documents an intentional change;
- add focused regression tests only for current auth endpoints affected by the migration.

Working-state requirement:

- login endpoint behavior is known and documented/tested;
- registration endpoint behavior is known and documented/tested;
- password reset/change endpoints are smoke-checked if present in the current app flow;
- frontend auth expectations are not silently changed.

Result: auth migration is reviewable without being hidden inside the full dependency upgrade.

### Stage 4 — Authserver/runtime helper upgrade branch

Upgrade `authserver/` separately unless it is required by the backend runtime branch.

Implementation direction:

- decide whether `authserver` should use the same dependency manager as `apiserver`;
- bring over only authserver dependency/runtime changes;
- avoid broad formatting in the behavior branch;
- verify syntax and the documented start command.

Working-state requirement:

- authserver dependencies install;
- authserver modules compile/import;
- documented start command is current or a blocker is recorded.

Result: optional helper service upgrade is isolated from the main Django app.

### Stage 5 — Frontend runtime upgrade branch

Upgrade React/build/router separately from backend runtime work.

Implementation direction:

- bring over React, ReactDOM, react-scripts, Semantic UI, testing-library, and React Router changes as one reviewable frontend migration only if they are tightly coupled;
- if React Router changes dominate the diff, split router migration into its own stacked branch;
- keep backend changes out of this branch except documented API contract updates required by frontend build/runtime;
- avoid adding Puppeteer visual tests in this branch unless they are needed to verify the migration.

Working-state requirement:

- frontend dependency install succeeds;
- production build succeeds;
- local dev start succeeds or any current limitation is documented;
- login/registration route renders and reaches the configured API origin.

Result: frontend modernization is reviewable independently from Django/auth work.

### Stage 6 — Date/time library migration branch

Move `moment` -> `dayjs` separately if the frontend runtime PR is too large.

Implementation direction:

- bring over only date/time conversions;
- preserve existing formatting, timezone, and display behavior;
- add focused assertions or manual smoke notes for pages where date rendering is user-visible.

Working-state requirement:

- frontend build passes;
- key date-rendering pages still render;
- no backend changes are included.

Result: date behavior is reviewable separately from React/Router mechanics.

### Stage 7 — Formatting branch

Apply Ruff/import formatting only after behavior-changing backend PRs are stable.

Implementation direction:

- create a formatting-only branch;
- run the formatter consistently;
- do not change dependency versions, settings, URLs, serializers, models, or frontend behavior in this branch;
- keep the PR body explicit that this is formatting-only.

Working-state requirement:

- backend checks/tests pass with the same runtime as the preceding backend branch;
- diff contains no intentional behavior changes.

Result: maintainers can review behavior changes without formatting noise.

### Stage 8 — Frontend visual regression tooling branch

Add Puppeteer/pixelmatch/pngjs visual regression tooling after the frontend runtime is stable.

Implementation direction:

- bring over `webclient/e2e/*` and related dev dependencies;
- document how to run the visual tests locally;
- keep this separate from React/Router migration unless maintainers request otherwise.

Working-state requirement:

- frontend build passes;
- visual test command runs or a concrete environment blocker is documented;
- no backend changes are included.

Result: optional E2E tooling does not block the runtime upgrade.

### Stage 9 — Deploy baseline revalidation after upgrade stack lands

After backend/frontend runtime PRs land, rerun the deployment baseline and adjust only runtime parameters that changed.

Implementation direction:

- rerun Docker Compose build/start;
- rerun backend migrate/check/test/healthcheck;
- rerun frontend build/start smoke;
- rerun local Ansible/deployment smoke where available;
- update deployment docs for changed commands or env vars only.

Working-state requirement:

- upgraded app still has a reproducible local deploy path;
- any deploy changes are small and tied to actual runtime changes.

Result: modernization does not invalidate the deployment workflow.

## Tests

Testing must be tied to the behavior changed by each branch.

Required by stage:

- split-map stage: no product tests; verify that `plans/03_upgrade_packages_split_map.md` exists, every changed file from `upgrade-packages` is assigned or rejected, shared/conflict files are called out, and each later stage has a proposed base/stack relationship.
- backend runtime stage: dependency resolution/install, `manage.py check`, clean migrations, existing backend tests, backend start, healthcheck; auth-specific failures must be avoided or assigned to Stage 3 before the Stage 2 PR is considered working.
- auth migration stage: focused tests/smoke for login, registration, logout/password flows that exist in the current app.
- authserver stage: dependency install, import/compile, documented start command if practical.
- frontend runtime stage: dependency install, production build, dev start or documented blocker, login/registration route smoke.
- date migration stage: frontend build and smoke of user-visible date pages.
- formatting stage: same backend checks as before formatting; no behavior assertions beyond proving no breakage.
- visual tooling stage: frontend build and visual test command or documented environment blocker.
- deploy revalidation stage: Docker/deploy checks from the deployment baseline.

Do not add tests for future member, donor, event, privacy, or signup features during this upgrade split unless those behaviors are changed by a specific branch.

## Regression and Blind-Spot Analysis

Expected risks and required actions:

- Dependency manager ambiguity: choose and document the canonical install path before changing runtime requirements.
- `requirements.txt` vs `pyproject.toml` drift: do not leave contradictory install instructions without an explicit transition rule.
- Auth behavior drift: avoid copying behavior-changing auth hunks in Stage 2; protect login/registration response shapes before merging Stage 3 auth migration.
- Formatting hides behavior changes: keep Ruff formatting out of behavior PRs.
- Frontend router migration breaks deep links: smoke key routes after React Router changes.
- Date migration changes display behavior: smoke pages with date/time output.
- Deploy baseline becomes stale: rerun Docker/deploy checks after runtime PRs land.
- Large branch conflicts: use `upgrade-packages` as source/reference, not as the merge target.

## Dependencies

Suggested order:

1. merge or keep separate the current deploy baseline PR;
2. create `plans/03_upgrade_packages_split_map.md` as the split-map artifact;
3. backend runtime upgrade;
4. backend auth migration;
5. authserver upgrade if needed;
6. frontend runtime/router upgrade;
7. date-library migration if not included in frontend runtime;
8. formatting-only PR;
9. visual regression tooling PR;
10. deploy revalidation after runtime changes land.

Branches may be stacked when one stage cannot work without the previous stage. Do not open independent branches that cannot merge cleanly into the intended base.

## Decisions / Defaults for Stage Plans

Use these defaults unless a maintainer explicitly chooses a different path in a detailed stage plan.

- Backend dependency workflow target: make `uv` / `pyproject.toml` the canonical backend workflow. Keep `requirements.txt` only as a temporary compatibility artifact if maintainers want it, and document which file is authoritative.
- Backend version target: use Django 5.2 LTS if the dependency set supports it. If not, use the newest Django 5.x version that passes the backend runtime baseline. Do not target Django 6 in this upgrade sequence.
- `apiserver` first, `authserver` later unless `authserver` blocks the main backend runtime checks.
- Split React/build-tool upgrade from React Router migration where practical. If package compatibility forces them together, keep the commits and test notes clearly separated inside the frontend stage.
- Use exactly one frontend lockfile. Prefer the lockfile maintainers already use; do not keep both `yarn.lock` and `package-lock.json` without an explicit transition rule.
- Auth regression scope is the current frontend-observable baseline: login, logout/current-session behavior, registration, and password reset/change only if linked or required by the current frontend flow.
- Keep the large `upgrade-packages` PR open as a reference/tracking PR until split replacement PRs cover its useful changes; then close it with links to the replacement PRs.

## Open Questions

These are intentionally limited to decisions that cannot be answered from the code alone.

- Do maintainers approve `uv` / `pyproject.toml` as the backend canonical dependency workflow, or do they require `requirements.txt` to remain authoritative during the transition?
- Which frontend package manager/lockfile do maintainers want as the project standard if the current repo history is ambiguous?
- Should the large `upgrade-packages` PR stay open as a tracking PR, or should maintainers close it once the split-map artifact is created?
