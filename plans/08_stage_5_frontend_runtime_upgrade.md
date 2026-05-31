# Stage 5 Plan — Frontend Runtime Upgrade

## Problem / Goal

Upgrade the React frontend runtime/build stack from the current React 16 / React Router 5 / react-scripts 3 baseline to the upgraded stack already explored in `upgrade-packages`, while keeping the branch working and excluding visual-regression tooling.

This stage implements Stage 5 from the umbrella plan. Because React 18, react-scripts 5, Semantic UI, React Router 6, and several component package updates are tightly coupled in the existing branch, this stage treats them as one frontend runtime migration. Date-library changes may be included only where they are already necessary for the copied frontend to compile; any remaining date behavior review belongs to Stage 6.

## Expected Behavior

From this branch:

1. frontend dependencies install with the selected frontend package workflow;
2. production build completes;
3. React 18 entrypoint is used;
4. React Router 6 route structure compiles;
5. login/registration routes still render as part of the production build;
6. no backend runtime/auth behavior changes are made;
7. Puppeteer/pixelmatch visual regression tooling is not added in this stage.

## Architecture

Keep frontend ownership in `webclient/`:

- `webclient/package.json` and lockfile own frontend dependency/runtime setup;
- `webclient/src/index.js` owns React 18 root creation;
- `webclient/src/App.js` owns React Router route structure;
- route/component files own local migration fixes required by React Router 6 and updated package APIs.

Use `upgrade-packages` as a source for frontend hunks only. Exclude `webclient/e2e/` and E2E scripts/dev dependencies from this stage.

## Touched Files

webclient/.gitignore
webclient/package.json
webclient/yarn.lock
webclient/public/index.html
webclient/src/Account.js
webclient/src/AddNewTool.js
webclient/src/Admin.js
webclient/src/AdminMembers.js
webclient/src/AdminTransactions.js
webclient/src/App.js
webclient/src/Auth.js
webclient/src/Cards.js
webclient/src/Charts.js
webclient/src/Classes.js
webclient/src/Courses.js
webclient/src/Debug.js
webclient/src/Display.js
webclient/src/Footer.js
webclient/src/Garden.js
webclient/src/Home.js
webclient/src/InstructorClasses.js
webclient/src/InstructorCourses.js
webclient/src/LoginSignup.js
webclient/src/ManageScroll.js
webclient/src/Members.js
webclient/src/Quiz.js
webclient/src/Sign.js
webclient/src/Storage.js
webclient/src/Training.js
webclient/src/Transactions.js
webclient/src/Usage.js
webclient/src/dark.css
webclient/src/index.js
webclient/src/light.css
webclient/src/spaceport/scene.js
webclient/src/utils.js
plans/08_stage_5_frontend_runtime_upgrade.md
plans/08_stage_5_frontend_runtime_upgrade_verification.md

## New Files

webclient/src/Usage.js
plans/08_stage_5_frontend_runtime_upgrade.md
plans/08_stage_5_frontend_runtime_upgrade_verification.md

## Implementation Steps

1. Start from `stage-4-authserver-runtime-upgrade`.
2. Restore frontend runtime files from `upgrade-packages`, excluding `webclient/e2e/` and `webclient/package-lock.json`.
3. Keep `yarn.lock` as the single frontend lockfile for this stage because the project already used Yarn.
4. Remove E2E scripts and Puppeteer/pixelmatch/pngjs dev dependencies from `package.json` if they are copied from `upgrade-packages`.
5. Run dependency install with Yarn via Corepack if the environment does not provide a standalone `yarn` binary.
6. Run production build.
7. If build fails, fix only frontend runtime/router/package API issues in this stage.
8. Record verification commands/results.

## Tests

Required commands:

```bash
cd webclient
corepack yarn install --frozen-lockfile
corepack yarn build
```

Additional static checks:

```bash
python3 -m json.tool webclient/package.json >/dev/null
git diff --check
```

Expected results:

- dependency install succeeds;
- production build succeeds;
- JSON syntax is valid;
- diff whitespace check passes.

## Open Questions

None for this stage. If maintainers prefer npm/package-lock instead of Yarn, that should be a separate workflow decision.

## Regression and Blind-Spot Analysis

Risk: The `upgrade-packages` frontend diff includes E2E tooling that belongs to Stage 8.
Action: do not copy `webclient/e2e/`, `package-lock.json`, or E2E scripts/dev dependencies.

Risk: Date-library changes may be mixed into components needed for the runtime build.
Action: allow only the date changes required for the restored frontend to compile; Stage 6 will review date behavior separately.

Risk: Frontend build may depend on backend route behavior not verified here.
Action: Stage 5 verifies compile/build only; Stage 9 will rerun deploy baseline after frontend/backend upgrade branches land together.
