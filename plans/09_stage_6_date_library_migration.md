# Stage 6 Plan — Date Library Migration

## Problem / Goal

Complete the date-library portion of the `upgrade-packages` split without changing frontend runtime, routing, backend, auth, deployment, formatting, or visual-test tooling.

Stage 5 intentionally kept `moment` because `react-datetime` still requires it for the current frontend build. Stage 6 therefore removes direct application usage of Moment where practical while preserving a working React 18 / `react-scripts` 5 frontend.

## Expected Behavior

After this stage:

- application source code no longer imports or calls Moment directly for migrated paths;
- Balloon elapsed-time rendering keeps the same displayed shape:
  - `HHh MMm SS.s ago` for last-position age;
  - `L+Nd HH:MM:SS.s` for mission duration;
- `moment` remains in `webclient/package.json` only as a compatibility dependency for `react-datetime` unless `react-datetime` is replaced in a separate plan;
- frontend install/build continues to work with Yarn;
- no backend, auth, router, deployment, Puppeteer, npm-lockfile, or formatting-only changes are included.

## Architecture

This stage is stacked on `stage-5-frontend-runtime-upgrade`.

Use `dayjs` and bundled Day.js plugins for application date calculations. Preserve the existing frontend dependency workflow from Stage 5:

- Yarn remains canonical;
- `webclient/yarn.lock` remains the frontend lockfile;
- `package-lock.json` is not introduced;
- `moment` can remain as a dependency while `react-datetime` requires it.

The main known direct Moment usage after Stage 5 is `webclient/src/Balloon.js`. Other date/time conversions were already brought over from `upgrade-packages` during Stage 5 because the restored frontend source already used `dayjs` broadly.

## Touched Files

- `webclient/src/Balloon.js`
- `plans/09_stage_6_date_library_migration.md`
- `plans/09_stage_6_date_library_migration_verification.md`

## New Files

- `plans/09_stage_6_date_library_migration.md`
- `plans/09_stage_6_date_library_migration_verification.md`

## Implementation Steps

1. Confirm the branch starts from `stage-5-frontend-runtime-upgrade`.
2. Search `webclient/src` for direct Moment usage.
3. Migrate `webclient/src/Balloon.js` from `moment-timezone` to `dayjs` with the `utc` and `duration` plugins.
4. Preserve the current timer update behavior and output strings.
5. Do not remove `moment` from `package.json` while `react-datetime` requires it.
6. Do not copy unrelated date changes from `upgrade-packages` unless they are required for direct Moment usage removal.
7. Record verification results.

## Tests

Required local checks:

- `grep -R "from 'moment'\|from \"moment\"\|require('moment')\|moment(" -n webclient/src` returns no direct application Moment usage;
- `python3 -m json.tool webclient/package.json >/dev/null` passes;
- `git diff --check` passes.

Required external/frontend checks where Yarn install is available:

```bash
cd webclient
rm -rf node_modules
corepack yarn install --frozen-lockfile
corepack yarn build
```

Manual smoke target after build:

- open the Balloon page/route if available and confirm elapsed-time strings still render in the same shape.

## Open Questions

- Should `react-datetime` be replaced later so `moment` can be removed from `package.json` completely?
