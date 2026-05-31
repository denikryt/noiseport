#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../deploy/ansible"

export ANSIBLE_LOCAL_TEMP=${ANSIBLE_LOCAL_TEMP:-/tmp/ansible-local}
export ANSIBLE_REMOTE_TEMP=${ANSIBLE_REMOTE_TEMP:-/tmp/ansible-remote}
mkdir -p "$ANSIBLE_LOCAL_TEMP" "$ANSIBLE_REMOTE_TEMP"

ansible-playbook --syntax-check noiseport_local_smoke.yml
python3 render_templates.py
test -s /tmp/noiseport-ansible-smoke/noiseport.env
test -s /tmp/noiseport-ansible-smoke/secrets.py
test -s /tmp/noiseport-ansible-smoke/noiseport.service
test -s /tmp/noiseport-ansible-smoke/noiseport-run-hourly.service
test -s /tmp/noiseport-ansible-smoke/Caddyfile
