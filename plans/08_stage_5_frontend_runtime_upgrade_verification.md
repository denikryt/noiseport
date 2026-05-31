# Stage 5 Verification — Frontend Runtime Upgrade

## Branch

`stage-5-frontend-runtime-upgrade`

## Status

Blocked before implementation commit.

## What Was Attempted

A trial restore of frontend runtime files from `upgrade-packages` was attempted with `webclient/e2e/` and `webclient/package-lock.json` excluded. The trial changes were not committed because the branch could not be verified to a safe working state in this environment.

## Commands Run

```bash
cd webclient
corepack yarn --version
```

Result: fail. Corepack attempted to fetch Yarn metadata from `registry.npmjs.org` and failed with DNS/network errors.

```bash
cd webclient
corepack prepare yarn@1.22.22 --activate
```

Result: fail. Corepack attempted to fetch Yarn from `registry.yarnpkg.com` and failed with DNS/network errors.

```bash
cd webclient
npm install --package-lock-only --ignore-scripts
```

Result: fail. npm reported a peer-dependency conflict between React 18 and `react-qr-code@2.0.1`.

```bash
cd webclient
npm install --legacy-peer-deps --no-audit --no-fund
```

Result: not usable. The command did not complete within the available time and repeatedly retried corrupted tarball downloads from the package registry mirror.

```bash
cd webclient
npm run build
```

Result: fail because dependencies were not installed; `react-scripts` was missing.

## Blocker

Stage 5 cannot be completed safely in this environment until the frontend package workflow is decided and installable:

- use Yarn and ensure Yarn is available to reviewers/CI, or
- switch to npm/package-lock and resolve peer dependencies intentionally.

The current umbrella default says to keep one frontend lockfile and prefer the existing workflow. The project currently has `yarn.lock`, but this sandbox does not have a usable Yarn binary without network access through Corepack.

## Next Concrete Action

Before implementing Stage 5 code changes, update the Stage 5 plan or maintainer decision with one explicit frontend package workflow:

1. keep Yarn as canonical and require `yarn install --frozen-lockfile`; or
2. move to npm with `package-lock.json` and explicitly handle React 18 peer conflicts.

After that decision, rerun Stage 5 by restoring frontend runtime files selectively from `upgrade-packages` and verifying dependency install plus production build.
