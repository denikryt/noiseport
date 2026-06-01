#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../webclient"
corepack yarn install --frozen-lockfile
corepack yarn build
