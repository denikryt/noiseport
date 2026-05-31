# Stage 9 Plan — Deploy Revalidation After Upgrade Stack

## Problem / Goal

Revalidate the existing Phase 1 deployment baseline against the upgraded stack produced by the split upgrade stages.

The deployment baseline was created for the old runtime. This stage brings that deployment mechanism onto the upgraded branch and adjusts only deployment/runtime parameters required by the upgraded app.

## Expected Behavior

After this stage:

- the upgraded stack contains the Phase 1 deployment files;
- Docker/Compose and deploy docs refer to the current backend/frontend commands;
- backend install/check/test/migrate/healthcheck commands remain documented;
- frontend install/build commands remain documented;
- no product feature, auth behavior, frontend UI, formatting, or visual-test behavior is intentionally changed.

## Architecture

This stage is based on `stage-8-visual-regression-tooling` and integrates the deployment baseline from `upgrade/deploy-baseline-docs`.

The deployment baseline remains a local/dev reproducibility and Noisebridge infra planning aid. It is not treated as production architecture.

## Touched Files

Likely deployment files from the deploy-baseline branch:

- `Dockerfile`
- `docker-compose.yml`
- `.dockerignore`
- `.env.example`
- `README.md`
- `docs/dev_apiserver.md`
- `docs/dev_webclient.md`
- `docs/dev_running.md`
- `docs/deploy/noisebridge_infra_changes.md`
- `docs/deploy/deployment_verification.md`
- `scripts/check_backend.sh`
- `scripts/check_frontend.sh`
- `scripts/check_ansible_smoke.sh`

Plan/verification files:

- `plans/12_stage_9_deploy_revalidation.md`
- `plans/12_stage_9_deploy_revalidation_verification.md`

## New Files

- `plans/12_stage_9_deploy_revalidation.md`
- `plans/12_stage_9_deploy_revalidation_verification.md`

## Implementation Steps

1. Start from `stage-8-visual-regression-tooling`.
2. Bring in the Phase 1 deployment baseline from `upgrade/deploy-baseline-docs`.
3. Resolve conflicts in favor of the upgraded runtime where runtime commands changed.
4. Keep changes limited to deployment setup/docs/scripts.
5. Run static checks that are possible locally.
6. Record any Docker/Compose runtime checks that cannot run in this sandbox.

## Tests

Required local checks:

- deployment YAML parses;
- shell scripts parse with `bash -n`;
- `python3 -m json.tool webclient/package.json >/dev/null` passes;
- backend checks/tests pass if the scripts can run without Docker;
- frontend build is documented as externally verified if Yarn remains unavailable locally;
- `git diff --check` passes.

Required external checks where Docker/Yarn are available:

```bash
docker compose build
docker compose up
# then run documented backend/frontend healthcheck commands
```

## Open Questions

- Should the deployment branch be opened only after deploy-baseline and upgrade stack branches are merged, or as a stacked branch for review?
