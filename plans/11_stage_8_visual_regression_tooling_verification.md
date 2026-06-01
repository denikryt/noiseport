# Stage 8 Verification — Frontend Visual Regression Tooling

## Branch

`stage-8-visual-regression-tooling`

## Scope Verified

This branch adds visual-regression tooling only:

- `webclient/e2e/` Jest/Puppeteer files;
- `test:e2e`, `test:e2e:baseline`, and `test:e2e:compare` scripts;
- `puppeteer`, `pixelmatch`, and `pngjs` dev dependencies.

It keeps Yarn as the frontend package workflow and does not add `package-lock.json`.

## Commands Run

```bash
python3 -m json.tool webclient/package.json >/dev/null
```

Result: pass.

```bash
node --check webclient/e2e/__tests__/baseline.js
node --check webclient/e2e/__tests__/visual-regression.test.js
node --check webclient/e2e/helpers.js
node --check webclient/e2e/jest.config.js
```

Result: pass.

```bash
test ! -e webclient/package-lock.json
```

Result: pass.

```bash
find webclient/e2e -path '*__screenshots__*'
```

Result: pass. No generated screenshots are present.

```bash
grep -R "WRzN\|testy.mctestface" -n webclient/e2e
```

Result: pass. Hard-coded credentials from the reference branch were not copied.

```bash
git diff --check
```

Result: pass.

## Full Visual Test Verification

Not run in this sandbox. The full visual tests require installed frontend dependencies, a running frontend/backend, a browser executable, and a test account.

Reviewer command:

```bash
cd webclient
corepack yarn install --frozen-lockfile
E2E_USERNAME=<user> E2E_PASSWORD=<password> corepack yarn test:e2e:baseline
E2E_USERNAME=<user> E2E_PASSWORD=<password> corepack yarn test:e2e:compare
```

Optional base URL override:

```bash
E2E_BASE_URL=http://localhost:3000
```

## Self-Check

- Visual tooling added: yes.
- Hard-coded credentials removed: yes.
- Screenshots excluded: yes.
- Frontend runtime/router/date code changed: no.
- Backend files changed: no.
- npm lockfile added: no.
- Local static checks pass: yes.
