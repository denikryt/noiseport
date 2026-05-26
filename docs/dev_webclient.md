# Web Client Development Setup

This document describes the Phase 1 baseline for the current React dependency set. It does not upgrade React, React Router, or date/time libraries.

## Runtime

Use Node 14 with Yarn 1 for the current `react-scripts@3.4.1` stack.

## Install Dependencies

```sh
cd webclient
yarn install --frozen-lockfile
```

## Configure API Origin

For local development, the web client defaults to `http://<hostname>:8000` when served from a local dev port. You can override the backend and static origins with Create React App environment variables:

```sh
export REACT_APP_API_URL=http://127.0.0.1:8000
export REACT_APP_STATIC_URL=http://127.0.0.1:8000/static
```

## Running

```sh
HOST=0.0.0.0 REACT_APP_API_URL=http://127.0.0.1:8000 yarn start
```

Or:

```sh
yarn start:local
```

The web client runs on `http://127.0.0.1:3001/`.

## Build Check

```sh
yarn build
```

Or from the repository root:

```sh
scripts/check_frontend.sh
```
