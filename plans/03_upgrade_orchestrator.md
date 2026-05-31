# Orchestrator Plan — Execute Upgrade Split Stages

## Problem / Goal

Run the split described in `plans/02_upgrade_packages_split_umbrella.md` as a repeatable stage-by-stage process.

This file is procedural. It does not decide technical scope. Technical scope, stage boundaries, dependencies, and working-state requirements live in the umbrella plan and in each detailed stage plan.

## Expected Behavior

For each umbrella stage, produce:

- one detailed stage plan in `plans/`;
- one dedicated implementation branch;
- one focused implementation matching that stage plan;
- one verification note with commands/results;
- one commit;
- one Git bundle for that branch.

Do not merge or directly base work on the broad `upgrade-packages` branch. Use it only as a reference/source for selective hunks.

## Touched Files

This orchestrator does not implement product code.

Expected plan files created during execution:

- `plans/04_stage_1_split_map.md`
- `plans/05_stage_2_backend_runtime_upgrade.md`
- `plans/06_stage_3_backend_auth_migration.md`
- `plans/07_stage_4_authserver_runtime_upgrade.md`
- `plans/08_stage_5_frontend_runtime_upgrade.md`
- `plans/09_stage_6_date_library_migration.md`
- `plans/10_stage_7_formatting.md`
- `plans/11_stage_8_visual_regression_tooling.md`
- `plans/12_stage_9_deploy_revalidation.md`

Each detailed stage plan must list its own implementation files.

## New Files

- `plans/03_upgrade_orchestrator.md`

## Execution Sequence

Repeat this sequence for every stage in the umbrella plan.

### 1. Start from a clean state

1. Confirm the repository path.
2. Confirm `git status` is clean.
3. Confirm the intended base branch for the stage.
4. Confirm `upgrade-packages` exists locally as a reference branch.
5. If the stage depends on a previous stage, confirm that previous branch/bundle exists.

Do not start from a dirty or ambiguous checkout.

### 2. Read the controlling documents

Before each stage, read these files completely from these exact paths:

1. `/mnt/data/noiseport2_clone/plans/03_upgrade_orchestrator.md`
2. `/mnt/data/noiseport2_clone/plans/02_upgrade_packages_split_umbrella.md`
3. `/mnt/data/noiseport_rules_reference/AGENTS.md`
4. the previous stage plan in `/mnt/data/noiseport2_clone/plans/`, if the current stage depends on it

### 3. Select the next umbrella stage

Process stages in umbrella order:

1. Stage 1 — Inventory and split map for `upgrade-packages`
2. Stage 2 — Backend runtime upgrade
3. Stage 3 — Backend auth migration
4. Stage 4 — Authserver/runtime helper upgrade
5. Stage 5 — Frontend runtime upgrade
6. Stage 6 — Date/time library migration, if split from Stage 5
7. Stage 7 — Formatting
8. Stage 8 — Frontend visual regression tooling
9. Stage 9 — Deploy baseline revalidation after upgrade stack lands

Stage 0 is the existing deploy-baseline work and is not reimplemented here.

### 4. Study the code before planning

For the selected stage:

1. inspect the relevant files on the intended base branch;
2. inspect the matching files/hunks on `upgrade-packages`;
3. identify which hunks belong to this stage;
4. identify which hunks must stay out of this stage;
5. identify whether the stage depends on previous-stage changes.

Do not write the stage plan from the umbrella description alone.

### 5. Write the detailed stage plan

Create the next stage plan in `/mnt/data/noiseport2_clone/plans/` before implementation.

The source of truth for the plan format and required content is the exact file `/mnt/data/noiseport_rules_reference/AGENTS.md`. Follow that file exactly, including the required plan sections, codebase study requirement, test/verification requirements, risk/blind-spot analysis, and stop condition for unplanned work.

Use the umbrella plan to define the stage scope and boundary. Use this orchestrator only to enforce the sequence of actions.

The stage plan must also make clear:

- which umbrella stage it implements;
- which branch it starts from;
- which hunks or files may be reused from `upgrade-packages`;
- which nearby changes from `upgrade-packages` are explicitly out of scope;
- what counts as a working final branch state.

If the stage boundaries are unclear, resolve the boundary in the stage plan before writing code.

### 6. Create the stage branch

After the detailed stage plan exists:

```bash
git checkout <stage-base-branch>
git checkout -b <stage-branch-name>
```

Use one branch per umbrella stage. Do not combine stages in one branch.

### 7. Implement only the current stage

Use the stage plan as the implementation boundary.

Allowed transfer methods from `upgrade-packages`:

```bash
git restore --source upgrade-packages -- <path>
git checkout upgrade-packages -- <path>
git add -p <path>
git cherry-pick <commit>
git diff <base>..upgrade-packages -- <path>
```

Prefer selective hunks when a file mixes unrelated changes.

If implementation requires work outside the stage plan, stop, update the stage plan, then continue.

### 8. Verify the stage

Run the verification commands listed in the detailed stage plan.

Record:

- commands run;
- pass/fail result;
- exact failure text for failures;
- whether failures are pre-existing, introduced, or environment-limited;
- how a reviewer can rerun the check.

A stage cannot be considered complete without a verification note.

### 9. Self-check before commit

Before committing:

1. compare implementation against the detailed stage plan;
2. confirm all planned files were handled;
3. confirm no unplanned files were changed;
4. run `git diff --check`;
5. review `git diff --stat` for scope creep;
6. inspect copied hunks from `upgrade-packages` for unrelated changes;
7. confirm no secrets, local databases, build artifacts, screenshots, or caches are staged.

Fix issues before committing.

### 10. Commit and bundle

Commit only the completed stage:

```bash
git add <planned-files>
git commit -m "<focused stage message>"
```

Create and verify a bundle:

```bash
git bundle create ../<stage-branch-name>.bundle <stage-branch-name>
git bundle verify ../<stage-branch-name>.bundle
```

Record:

- branch name;
- commit hash;
- bundle path;
- verification summary;
- blockers or follow-ups.

### 11. Continue to the next stage

After a verified bundle exists, move to the next umbrella stage.

Stop only if:

- the current stage cannot reach a safe final state;
- the next stage depends on an unavailable maintainer decision;
- required tooling/network access is unavailable and no safe fallback exists;
- the next stage requires work outside the umbrella plan;
- verification reveals a behavior break whose fix is not covered by the current or next stage plan.

If stopping is required, write the blocker and the next concrete action.
