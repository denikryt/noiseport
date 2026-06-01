# Stage 8 Plan — Frontend Visual Regression Tooling

## Problem / Goal

Add the optional visual-regression test tooling from `upgrade-packages` after the frontend runtime branch is stable.

This stage adds tooling only. It must not change React runtime dependencies beyond the dev dependencies required by the visual tests, must not change backend code, and must not hard-code real credentials or secrets.

## Expected Behavior

After this stage:

- reviewers can run a documented Puppeteer/Jest baseline capture command;
- reviewers can run a documented Puppeteer/Jest comparison command;
- visual screenshots are kept out of git;
- test credentials and base URL are supplied by environment variables;
- frontend package workflow remains Yarn-only with `yarn.lock` as the lockfile;
- no backend, deployment, auth, runtime, Router, date-library, or formatting changes are included.

## Architecture

This stage is based on `stage-6-date-library-migration`, because visual tooling validates the upgraded frontend stack.

Use the `upgrade-packages` E2E files as a reference, but do not copy hard-coded credentials. The helper should read:

- `E2E_BASE_URL`, defaulting to `http://localhost:3000`;
- `E2E_USERNAME`;
- `E2E_PASSWORD`.

If username/password are absent, the visual tests should fail with a clear message instead of using embedded credentials.

## Touched Files

- `webclient/package.json`
- `webclient/yarn.lock`
- `webclient/e2e/README.md`
- `webclient/e2e/__tests__/baseline.js`
- `webclient/e2e/__tests__/visual-regression.test.js`
- `webclient/e2e/helpers.js`
- `webclient/e2e/jest.config.js`
- `plans/11_stage_8_visual_regression_tooling.md`
- `plans/11_stage_8_visual_regression_tooling_verification.md`

## New Files

- `webclient/e2e/README.md`
- `webclient/e2e/__tests__/baseline.js`
- `webclient/e2e/__tests__/visual-regression.test.js`
- `webclient/e2e/helpers.js`
- `webclient/e2e/jest.config.js`
- `plans/11_stage_8_visual_regression_tooling.md`
- `plans/11_stage_8_visual_regression_tooling_verification.md`

## Implementation Steps

1. Start from `stage-6-date-library-migration`.
2. Restore the E2E file structure from `upgrade-packages`.
3. Replace hard-coded credentials and base URL with environment variables.
4. Add `test:e2e`, `test:e2e:baseline`, and `test:e2e:compare` scripts.
5. Add only the dev dependencies required by the visual tests: `puppeteer`, `pixelmatch`, and `pngjs`.
6. Keep `package-lock.json` out of the branch.
7. Do not add generated screenshots.
8. Run static checks locally and document the full visual-test command for reviewers.

## Tests

Required local checks:

- `python3 -m json.tool webclient/package.json >/dev/null` passes;
- `node --check` passes for each E2E JavaScript file;
- `test ! -e webclient/package-lock.json` passes;
- `find webclient/e2e -path '*__screenshots__*'` returns no generated screenshot files;
- `git diff --check` passes.

Required external checks where frontend dependencies, browser download, and a running test instance are available:

```bash
cd webclient
corepack yarn install --frozen-lockfile
E2E_USERNAME=<user> E2E_PASSWORD=<password> corepack yarn test:e2e:baseline
E2E_USERNAME=<user> E2E_PASSWORD=<password> corepack yarn test:e2e:compare
```

## Open Questions

- Which non-secret test account should maintainers use for visual-regression checks?
- Should CI ever run these visual tests, or should they remain local/manual tooling?
