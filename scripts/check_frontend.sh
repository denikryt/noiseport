#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../webclient"
yarn install --frozen-lockfile
yarn build
