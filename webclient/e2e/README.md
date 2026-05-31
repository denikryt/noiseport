# Visual Regression Tests

Puppeteer tests for comparing key Noiseport frontend pages during dependency upgrades.

## Requirements

- frontend dependencies installed with Yarn;
- frontend dev server running;
- API/backend available to the frontend;
- a non-secret test account.

## Environment

```bash
export E2E_BASE_URL=http://localhost:3000
export E2E_USERNAME=<test-user>
export E2E_PASSWORD=<test-password>
```

`E2E_BASE_URL` defaults to `http://localhost:3000`. `E2E_USERNAME` and `E2E_PASSWORD` are required. Do not commit real credentials.

## Commands

```bash
corepack yarn test:e2e:baseline
corepack yarn test:e2e:compare
```

Generated screenshots are written under `webclient/e2e/__screenshots__/`, which is ignored by git.
