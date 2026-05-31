# Stage 5 Verification — Frontend Runtime Upgrade

## Branch

`stage-5-frontend-runtime-upgrade`

## Status

Implemented from the `upgrade-packages` reference branch, with local verification limited by package-manager/network availability in this environment.

## Scope Verified

The branch transfers frontend runtime/build migration changes only:

- React 18 dependency set;
- `react-scripts` 5 dependency set;
- React Router 6 code migration;
- React 18 root creation;
- updated component APIs needed by the restored frontend;
- `yarn.lock` as the only frontend lockfile.

The branch intentionally excludes:

- `webclient/e2e/`;
- `webclient/package-lock.json`;
- Puppeteer, pixelmatch, and pngjs dependencies;
- E2E scripts;
- backend/runtime/auth changes.

## Commands Run

```bash
python3 -m json.tool webclient/package.json >/dev/null
```

Result: pass.

```bash
grep -R "Switch\|useHistory\|Redirect\|withRouter" -n webclient/src
```

Result: pass. No React Router 5-only API usage found in `webclient/src`.

```bash
test ! -e webclient/package-lock.json
test ! -d webclient/e2e
grep -n "test:e2e\|puppeteer\|pixelmatch\|pngjs" webclient/package.json
```

Result: pass. Stage 8 visual-regression tooling is not included.

```bash
git diff --check
```

Result: pass.

## Install / Build Verification

Required command from the stage plan:

```bash
cd webclient
corepack yarn install --frozen-lockfile
corepack yarn build
```

Result in this environment: not completed.

Reason: this sandbox does not have a usable Yarn 1 binary available without network access. Corepack attempted to fetch Yarn metadata from the npm registry and failed with DNS/network errors. An attempt to use a bundled Yarn binary also timed out during dependency resolution. npm was not used as a replacement because the umbrella plan keeps Yarn as the canonical frontend workflow for this stage and excludes `package-lock.json`.

## External Verification Required

A reviewer with normal registry access should run:

```bash
cd webclient
rm -rf node_modules
corepack yarn install --frozen-lockfile
corepack yarn build
```

Expected result:

- install succeeds using `yarn.lock`;
- production build succeeds without `NODE_OPTIONS=--openssl-legacy-provider`;
- no `package-lock.json` is generated or committed.

## Known Baseline Note

The old frontend baseline used `react-scripts@3.4.1` and `webpack@4`, which fails on Node 17+ / OpenSSL 3 with `ERR_OSSL_EVP_UNSUPPORTED`. This stage moves to `react-scripts@5.0.1`, so the target build should not require `NODE_OPTIONS=--openssl-legacy-provider`.

## Self-Check

- Planned frontend files changed: yes.
- Backend files changed: no.
- E2E tooling excluded: yes.
- npm lockfile excluded: yes.
- Yarn lockfile retained: yes.
- Static checks pass: yes.
- Production build verified locally: no, environment-limited; external verification required.
