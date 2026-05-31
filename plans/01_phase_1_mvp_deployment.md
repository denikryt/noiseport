# Phase 1 Plan — Deploy Current Checkout

## Problem / Goal

Build and verify a deployment mechanism for the current Noiseport checkout using the dependency versions already present in the project.

This phase does not upgrade Django, React, auth libraries, or other major dependencies. PR #2 is reference material for a later upgrade, not the base for this phase.

Phase 1 proves that the current project can be installed, configured, started, tested, and deployed reproducibly before product features or runtime modernization.

## Expected Behavior

From a fresh checkout, a contributor can:

1. install backend and frontend dependencies using current project files;
2. create local settings from an example file;
3. initialize a clean local database;
4. run the existing backend checks/tests;
5. start the backend and verify a healthcheck;
6. start the frontend and reach the login/registration flow;
7. create or access a first admin/test account through a documented path;
8. run the same baseline through Docker Compose;
9. run a local deployment-style smoke check;
10. run a local Ansible/deployment-automation smoke check without touching real Noisebridge hosts;
11. read a short document describing what must later change in the separate `infrastructure` repo.

## Architecture

Keep the existing project shape:

- `apiserver/` — Django/DRF backend;
- `webclient/` — React frontend;
- `authserver/` and `ldapserver/` — optional integrations, not required for the Phase 1 baseline;
- existing management commands remain the entry points for periodic jobs.

Deployment mechanism for this phase:

- target the current checkout and current dependency versions;
- Docker Compose is the local/dev reproducibility path;
- Ansible/systemd/Caddy is the planned Noisebridge infra path;
- both paths must use the same app-level contract: install, configure, migrate, check/test, start, healthcheck;
- runtime parameters must be configurable so a later dependency upgrade changes parameters, not the whole deployment structure.

Docker Compose is not the assumed production architecture. Noisebridge hosting should be planned as Ansible/systemd/Caddy integration in the separate infrastructure repo unless infra explicitly chooses containers.

## Touched Files

Expected:

README.md
AGENTS.md
apiserver/apiserver/secrets.py.example
apiserver/apiserver/settings.py
apiserver/apiserver/api/views.py
docs/dev_apiserver.md
docs/dev_webclient.md
docs/dev_running.md
webclient/package.json
webclient/src/utils.js

Only if needed by the verified current-checkout baseline:

apiserver/apiserver/urls.py
apiserver/apiserver/api/tests.py
apiserver/apiserver/api/test_api.py

Do not touch in this phase unless the current baseline cannot install without a small documented fix:

apiserver/requirements.txt

## New Files

plans/01_phase_1_mvp_deployment.md
docs/noisebridge_infra_changes.md
docs/phase_1_verification.md
Dockerfile
docker-compose.yml
.dockerignore
.env.example

Optional only if setup checks need wrappers or CI is stable enough to add now:

scripts/check_backend.sh
scripts/check_frontend.sh
scripts/check_ansible_smoke.sh
deploy/ansible/noiseport_local_smoke.yml
deploy/ansible/render_templates.py
deploy/ansible/sample_vars/noiseport.yml
deploy/ansible/templates/noiseport.env.j2
deploy/ansible/templates/noiseport.secrets.py.j2
deploy/ansible/templates/noiseport.service.j2
deploy/ansible/templates/noiseport-run-hourly.service.j2
deploy/ansible/templates/Caddyfile.j2
.github/workflows/backend.yml
.github/workflows/frontend.yml

## Implementation Steps

### 1. Record the current checkout baseline

Run the current project before changing deployment files.

Required checks:

- backend dependency install from the current dependency file;
- `python manage.py check`;
- migrations on a clean local database;
- existing backend tests;
- backend server start;
- healthcheck or smallest available route;
- frontend install/start/build command if available.

If something is already broken, document it as baseline status. Do not hide pre-existing failures inside Docker or Ansible changes.

Result: known current-state baseline.

### 2. Normalize local backend setup for the current stack

Update docs and example settings only enough to make the current backend setup reproducible.

Must cover:

- Python version used for the current dependency set;
- virtualenv/install command;
- local secrets/settings file;
- migrations;
- tests/checks;
- dev server;
- healthcheck command.

Do not upgrade Django or auth packages in this step.

Result: current backend can be installed and started from documented commands.

### 3. Verify clean database initialization

Confirm migrations work from an empty local database with the current code and dependency versions. If migration policy is unclear, record it as a follow-up instead of redesigning it here.

Result: backend can start against a clean local DB.

### 4. Confirm first-admin/test account path

Validate the current first-user/admin behavior or document a safe fallback command. Do not redesign onboarding.

Result: reviewers can log in to a fresh instance.

### 5. Verify frontend setup

Confirm the webclient installs, starts, and reaches the API in local mode. If API host behavior is hardcoded, add the smallest config needed for local/dev use.

Do not perform React 18, React Router v6, moment/dayjs, or visual-test migration in this phase.

Result: frontend can exercise the basic login/registration path on the current stack.

### 6. Make app settings deployable

Adjust app configuration only enough to support external deployment of the current checkout.

Must cover:

- hostnames from environment/settings, not Protospace constants;
- API origin configurable;
- API/frontend/static URL behavior configurable;
- database path/URL configurable;
- required secrets documented;
- healthcheck route stable.

Result: Docker and Ansible can configure Noiseport without patching source code.

### 7. Add minimal Docker Compose bootstrap

Add a small Compose setup for the current checkout.

Include only what is needed for the baseline:

- backend;
- database only if needed beyond local SQLite;
- frontend only if it is cheap and stable;
- worker/Redis only if the current baseline requires them.

Required commands:

- build/start;
- migrate;
- run tests or documented backend checks;
- check healthcheck;
- reset local data.

Do not add production TLS, nginx, certbot, Kubernetes, or secrets automation here.

Result: current Noiseport can be started reproducibly without relying on a developer's remembered local setup.

### 8. Run local app deployment smoke

After backend settings and Docker Compose are stable, perform a local deployment-style run in this environment.

Required checks:

- clean install from documented commands;
- clean database initialization;
- migrations;
- backend tests or documented backend checks;
- backend server start;
- healthcheck response;
- frontend build/start if frontend is in scope;
- login/registration page reachable if frontend setup changed.

If this fails, fix the relevant app setup before continuing to infra simulation.

Result: app deploy path works locally for the current checkout.

### 9. Write the infra-change document

Create `docs/noisebridge_infra_changes.md` in this project with only the required changes for the separate `infrastructure` repo.

It should specify:

- likely Ansible role files;
- host/group decision needed and owned by infra maintainers;
- placeholder hostnames until DNS/infra confirms them;
- Caddy reverse proxy change;
- env/secrets needed and owned through infra vault;
- systemd services/timers needed;
- first-staging SQLite default and server-DB requirement before real data;
- frontend/API routing default and configurability requirement;
- local Ansible smoke expectations.

Keep details out of the app plan unless they affect the app contract.

### 10. Run local Ansible/deployment automation smoke

Before applying any infrastructure change to a real Noisebridge host, test the deployment automation locally in this environment as far as practical.

Required checks:

- Ansible syntax check for the relevant playbook/role;
- check-mode run where supported;
- template rendering for env, systemd, and Caddy files with non-secret sample vars;
- disposable Docker/VM/localhost target if practical;
- second run or check-mode repeat to catch obvious idempotency mistakes.

This does not prove production readiness. It only catches bad variables, broken templates, missing files, and unsafe assumptions before real infra is touched.

If the local Ansible smoke cannot be run because the infra repo needs real-host assumptions, record the blocker in `docs/noisebridge_infra_changes.md` instead of guessing.

Result: deployment automation has a safe preflight path.

### 11. Document periodic commands

List existing periodic commands and how to run them manually:

- `run_minutely`
- `run_hourly`
- `run_daily`
- `run_weekly`

Do not decide the production scheduler in this phase.

### 12. Add CI baseline only if current checks are stable

Add CI only after the current backend setup command is reliable locally.

CI should run the same checks as the local baseline, not a broader future test strategy.

Result: future changes cannot silently break the current deployable baseline.

## Tests / Verification

Use tests and checks only where they reduce risk for this phase.

Required Phase 1 checks:

- current backend dependency install works or pre-existing failure is documented;
- `python manage.py check` passes or pre-existing failure is documented;
- migrations run on a clean local database;
- existing Django tests pass or pre-existing failures are documented;
- backend starts and healthcheck responds;
- frontend installs/builds/starts enough to reach login/registration flow;
- Docker Compose can build/start and run migrate/check/test/healthcheck commands;
- local app-deploy smoke passes;
- local Ansible/deploy-automation smoke passes or a concrete blocker is documented;
- CI is added only if it can run the same stable baseline checks.

Do not add tests for future member, donor, event, privacy, or signup features in this phase.

Add regression tests only for current setup behavior changed during this phase, for example:

- new healthcheck route;
- config/env fallback behavior;
- API origin or hostname handling if changed;
- login/registration endpoint behavior if setup changes affect it.

## Dependencies

Phase 1 must happen before feature work.

Internal order:

1. current checkout baseline;
2. backend setup normalization;
3. clean DB/test baseline;
4. frontend baseline;
5. deployable settings contract;
6. Docker Compose bootstrap;
7. local app deploy smoke;
8. infra-change document;
9. local Ansible/deploy-automation smoke;
10. CI baseline if current checks are stable.

Later Django 5.x / PR #2 migration must run through the same Docker and Ansible smoke checks after it lands.

## Safety Rules for This Phase

- Work in small, reversible commits.
- Do not mix dependency upgrades, formatting, frontend modernization, Docker, and infra changes in one patch.
- Record current behavior before changing setup or deployment files.
- If a check fails, determine whether it is pre-existing or introduced by the current change.
- Do not touch real Noisebridge hosts until local app deploy and local Ansible/deploy-automation smoke have passed or blockers are documented.
- Do not put secrets in this repo.
- Do not treat Docker Compose as the final production architecture.

## Risks / Compatibility Notes

- Current checkout may have stale dependency versions, but upgrading them is not in Phase 1.
- PR #2 is a large mixed upgrade branch. Use it later as a compatibility checklist, not as this phase's baseline.
- Existing docs still contain upstream Spaceport/Protospace assumptions.
- Payment, LDAP, email, and external auth should stay optional for local baseline.
- Frontend host assumptions may not match Noisebridge Caddy routing; make API origin configurable if needed for deployability.
- SQLite is acceptable for first smoke staging only. Use a server DB before real users/data.

## Decisions / Defaults

- Phase 1 targets the current checkout and current dependency versions.
- Django 5.x / PR #2 is not a blocker for this deploy-mechanism phase.
- Keep Noiseport close to canonical upstream `tannercollin/protospace`; prefer upstreamable generalizations and keep Noisebridge-only patches small.
- Noisebridge staging/production host is an infra-owner decision. Do not hard-code a host in the app plan.
- Placeholder hostnames: `noiseport.noisebridge.net` and `noiseport-staging.noisebridge.net`, pending DNS/infra approval.
- Prefer one public hostname with path routing. Keep frontend API origin configurable so infra can choose one-host or two-host routing.
- Infra maintainers own vault/host secrets. Noiseport maintainers own the list of required env vars and secret names.
- Add CI only after the current baseline checks are stable.

## Open Questions

- Which Noisebridge host/group should run staging?
- Which Noisebridge host/group should run production?
- Which public hostname should be approved by DNS/infra?
- Who owns the first deployed instance and vault secrets?
- Is SQLite acceptable for first staging smoke, or does infra require a server DB immediately?
- Can the local Ansible smoke run against a disposable Docker/VM target in this environment, or only syntax/check-mode?
