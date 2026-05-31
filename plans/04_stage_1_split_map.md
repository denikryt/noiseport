# Stage 1 Plan — Inventory and Split Map

## Problem / Goal

Create the analysis artifact required before splitting `upgrade-packages` into smaller reviewable branches.

This stage does not move production code. It studies the current `master`, the broad `upgrade-packages` branch, and the umbrella/orchestrator rules, then records where each changed file or hunk should go in later stages.

## Expected Behavior

After this stage:

1. `plans/03_upgrade_packages_split_map.md` exists.
2. The split map identifies the source/base branches used for analysis.
3. Every file changed by `upgrade-packages` is assigned to one stage, marked shared/conflict with required hunk separation, or rejected as out of scope.
4. Cleanly reusable commits and unsafe mixed commits are identified.
5. Later stage plans can use the split map instead of rediscovering the broad branch.

## Architecture

No product architecture changes are made.

The stage treats:

- `origin/master` as the base branch for comparison;
- `upgrade-packages` as read-only source/reference material;
- `plans/02_upgrade_packages_split_umbrella.md` as the stage-boundary source;
- `/mnt/data/noiseport_rules_reference/AGENTS.md` as the project-rule source for plan requirements.

## Touched Files

plans/02_upgrade_packages_split_umbrella.md
plans/03_upgrade_orchestrator.md

## New Files

plans/03_upgrade_packages_split_map.md
plans/04_stage_1_split_map.md
plans/04_stage_1_split_map_verification.md

## Implementation Steps

1. Confirm the repository branch state and that `upgrade-packages` exists.
2. Read the orchestrator, umbrella plan, and project rules file completely.
3. Compare `origin/master..upgrade-packages` by commit and changed file.
4. Classify commits by stage ownership and reuse strategy.
5. Classify each changed file by primary stage or shared/conflict status.
6. Identify files that should be rejected from the upgrade split unless a later stage proves they are required.
7. Record branch stack recommendations for later stage plans.
8. Record known conflicts and maintainer decisions that affect later stages.
9. Verify that every changed file in the broad branch appears in the split map.

## Tests

No product tests are required because this is an analysis-only stage.

Required verification:

- `git diff --name-status origin/master..upgrade-packages` is captured and compared against the split map.
- every changed file from that diff appears in `plans/03_upgrade_packages_split_map.md`;
- shared/conflict files are explicitly marked;
- out-of-scope files are explicitly marked;
- `git diff --check` passes for the documentation-only changes.

## Open Questions

No blocker for this stage.

The split map may record later maintainer decisions, but Stage 1 itself can complete without resolving them.

## Regression and Blind-Spot Analysis

Risk: a file from `upgrade-packages` is missed and later copied into the wrong stage.
Action: verify the map against `git diff --name-status origin/master..upgrade-packages`.

Risk: mixed files hide behavior changes inside formatting-only work.
Action: mark mixed files as shared/conflict and require hunk-level selection in later stages.

Risk: Stage 1 accidentally changes production code.
Action: only add plan/map/verification documents in this branch.
