# Web Client Development Setup

This document describes the upgraded React frontend runtime.

## Runtime

Use Node 20 with Yarn 1. The project keeps `yarn.lock` as the frontend lockfile.

## Install Dependencies

```sh
cd webclient
corepack yarn install --frozen-lockfile
```

## Configure API Origin

For local development, the web client defaults to `http://<hostname>:8000` when served from a local dev port. You can override the backend and static origins with Create React App environment variables:

```sh
export REACT_APP_API_URL=http://127.0.0.1:8000
export REACT_APP_STATIC_URL=http://127.0.0.1:8000/static
```

## Running

```sh
HOST=0.0.0.0 REACT_APP_API_URL=http://127.0.0.1:8000 corepack yarn start
```

Or:

```sh
corepack yarn start:local
```

The web client runs on `http://127.0.0.1:3001/` when using Docker Compose.

## Build Check

```sh
corepack yarn build
```

Or from the repository root:

```sh
scripts/check_frontend.sh
```
