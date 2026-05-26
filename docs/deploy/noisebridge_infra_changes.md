# Noisebridge Infrastructure Changes

This document records the exact `infrastructure` repo changes needed to deploy the current Noiseport checkout onto Noisebridge infrastructure.

Scope:

- target infra repo: `infrastructure`
- target staging group in these examples: `m6_noisebridge_net`
- deploy model: `systemd` + `gunicorn` + `memcached` + `Caddy`
- frontend is not a separate deployed service in this Phase 1 path

Do not put secrets in this repository.

## Assumptions

These instructions are based on the current Noiseport app and current `infrastructure` repo layout.

- `Docker Compose` remains local/dev bootstrap only.
- The backend dependency stack still expects Python 3.8.
- The target host/group already uses the shared `caddy` role from `infrastructure`.
- The target host/group can also use the existing `memcached` role from `infrastructure`.
- Hostnames below are staging placeholders until infra/DNS confirms the final name.

Current staging placeholder hostname used below:

- `noiseport-staging.noisebridge.net`

## Files to add or edit in `infrastructure`

Add:

```text
roles/noiseport/defaults/main.yml
roles/noiseport/handlers/main.yml
roles/noiseport/tasks/main.yml
roles/noiseport/templates/noiseport.env.j2
roles/noiseport/templates/noiseport.secrets.py.j2
roles/noiseport/templates/noiseport.service.j2
roles/noiseport/templates/noiseport-run-hourly.service.j2
roles/noiseport/templates/noiseport-run-hourly.timer.j2
group_vars/m6_noisebridge_net/noiseport.yml
group_vars/m6_noisebridge_net/noiseport-vault.yml
```

Edit:

```text
site.yml
templates/caddy/m6/Caddyfile.j2
```

## 1. Create the role skeleton and copy the existing templates

Run from any directory:

```sh
cd /path/to/infrastructure
mkdir -p roles/noiseport/{defaults,handlers,tasks,templates}

cp /path/to/noiseport/deploy/ansible/templates/noiseport.env.j2 \
  roles/noiseport/templates/

cp /path/to/noiseport/deploy/ansible/templates/noiseport.secrets.py.j2 \
  roles/noiseport/templates/

cp /path/to/noiseport/deploy/ansible/templates/noiseport.service.j2 \
  roles/noiseport/templates/

cp /path/to/noiseport/deploy/ansible/templates/noiseport-run-hourly.service.j2 \
  roles/noiseport/templates/
```

Create `roles/noiseport/templates/noiseport-run-hourly.timer.j2` in the `infrastructure` repo:

```ini
[Unit]
Description=Run Noiseport hourly maintenance

[Timer]
OnCalendar=hourly
Persistent=true

[Install]
WantedBy=timers.target
```

## 2. Add role defaults

Create `roles/noiseport/defaults/main.yml` in the `infrastructure` repo:

```yaml
---
noiseport_repo: https://github.com/noisebridge/noiseport
noiseport_version: c20c1d460ba4f331a903a7d54d5b9ac76c615127

noiseport_user: noiseport
noiseport_group: noiseport

noiseport_install_dir: /srv/noiseport
noiseport_venv_dir: /srv/noiseport/venv
noiseport_app_dir: /srv/noiseport/current
noiseport_data_dir: /var/lib/noiseport

noiseport_python_interpreter: python3.8
noiseport_bind_host: 127.0.0.1
noiseport_bind_port: 8000

noiseport_public_host: noiseport-staging.noisebridge.net
noiseport_api_host: noiseport-staging.noisebridge.net
noiseport_frontend_host: noiseport-staging.noisebridge.net
noiseport_allowed_hosts:
  - noiseport-staging.noisebridge.net
  - localhost

noiseport_sqlite_path: /var/lib/noiseport/db.sqlite3
noiseport_static_root: /var/lib/noiseport/static
noiseport_memcached_location: 127.0.0.1:11211
noiseport_default_from_email: Noiseport <noiseport@example.invalid>
```

## 3. Add role handlers

Create `roles/noiseport/handlers/main.yml` in the `infrastructure` repo:

```yaml
---
- name: Reload noiseport units
  systemd:
    daemon_reload: true

- name: Restart noiseport
  systemd:
    name: noiseport
    state: restarted

- name: Restart noiseport hourly timer
  systemd:
    name: noiseport-run-hourly.timer
    state: restarted
```

## 4. Add role tasks

Create `roles/noiseport/tasks/main.yml` in the `infrastructure` repo:

```yaml
---
- name: Install apt dependencies
  apt:
    name:
      - git
      - python3.8
      - python3.8-venv
      - python3-pip
      - virtualenv
      - build-essential
      - libffi-dev
      - libjpeg-dev
      - zlib1g-dev
    state: present
    update_cache: true
    cache_valid_time: 3600

- name: Create noiseport system group
  group:
    name: "{{ noiseport_group }}"
    state: present
    system: true

- name: Create noiseport system user
  user:
    name: "{{ noiseport_user }}"
    group: "{{ noiseport_group }}"
    home: "{{ noiseport_install_dir }}"
    createhome: false
    shell: /sbin/nologin
    system: true

- name: Create directories
  file:
    path: "{{ item }}"
    owner: "{{ noiseport_user }}"
    group: "{{ noiseport_group }}"
    state: directory
    mode: "0755"
  with_items:
    - "{{ noiseport_install_dir }}"
    - "{{ noiseport_data_dir }}"
    - "{{ noiseport_static_root }}"

- name: Checkout Noiseport repository
  become: true
  become_user: "{{ noiseport_user }}"
  git:
    repo: "{{ noiseport_repo }}"
    dest: "{{ noiseport_app_dir }}"
    version: "{{ noiseport_version }}"
  notify:
    - Restart noiseport

- name: Create Noiseport virtualenv toolchain
  become: true
  become_user: "{{ noiseport_user }}"
  pip:
    name:
      - "pip<24"
      - "setuptools<58"
      - wheel
    virtualenv: "{{ noiseport_venv_dir }}"
    virtualenv_python: "{{ noiseport_python_interpreter }}"

- name: Install Noiseport backend requirements
  become: true
  become_user: "{{ noiseport_user }}"
  pip:
    requirements: "{{ noiseport_app_dir }}/apiserver/requirements.txt"
    virtualenv: "{{ noiseport_venv_dir }}"
    virtualenv_python: "{{ noiseport_python_interpreter }}"
  notify:
    - Restart noiseport

- name: Render runtime env file
  template:
    src: noiseport.env.j2
    dest: "{{ noiseport_data_dir }}/noiseport.env"
    owner: root
    group: "{{ noiseport_group }}"
    mode: "0640"
  notify:
    - Restart noiseport

- name: Render secrets.py
  template:
    src: noiseport.secrets.py.j2
    dest: "{{ noiseport_app_dir }}/apiserver/apiserver/secrets.py"
    owner: root
    group: "{{ noiseport_group }}"
    mode: "0640"
  notify:
    - Restart noiseport

- name: Render noiseport.service
  template:
    src: noiseport.service.j2
    dest: /etc/systemd/system/noiseport.service
    owner: root
    group: root
    mode: "0644"
  notify:
    - Reload noiseport units
    - Restart noiseport

- name: Render noiseport-run-hourly.service
  template:
    src: noiseport-run-hourly.service.j2
    dest: /etc/systemd/system/noiseport-run-hourly.service
    owner: root
    group: root
    mode: "0644"
  notify:
    - Reload noiseport units

- name: Render noiseport-run-hourly.timer
  template:
    src: noiseport-run-hourly.timer.j2
    dest: /etc/systemd/system/noiseport-run-hourly.timer
    owner: root
    group: root
    mode: "0644"
  notify:
    - Reload noiseport units
    - Restart noiseport hourly timer

- name: Run database migrations
  become: true
  become_user: "{{ noiseport_user }}"
  command: "{{ noiseport_venv_dir }}/bin/python manage.py migrate --noinput"
  args:
    chdir: "{{ noiseport_app_dir }}/apiserver"
  environment:
    DEBUG: "false"
    BINDALL: "false"
    NOISEPORT_PUBLIC_HOST: "{{ noiseport_public_host }}"
    NOISEPORT_API_HOST: "{{ noiseport_api_host }}"
    NOISEPORT_FRONTEND_HOST: "{{ noiseport_frontend_host }}"
    NOISEPORT_ALLOWED_HOSTS: "{{ noiseport_allowed_hosts | join(',') }}"
    NOISEPORT_SQLITE_PATH: "{{ noiseport_sqlite_path }}"
    NOISEPORT_STATIC_ROOT: "{{ noiseport_static_root }}"
    NOISEPORT_MEMCACHED_LOCATION: "{{ noiseport_memcached_location }}"
    NOISEPORT_DEFAULT_FROM_EMAIL: "{{ noiseport_default_from_email }}"

- name: Run Django checks
  become: true
  become_user: "{{ noiseport_user }}"
  command: "{{ noiseport_venv_dir }}/bin/python manage.py check"
  args:
    chdir: "{{ noiseport_app_dir }}/apiserver"
  environment:
    DEBUG: "false"
    BINDALL: "false"
    NOISEPORT_PUBLIC_HOST: "{{ noiseport_public_host }}"
    NOISEPORT_API_HOST: "{{ noiseport_api_host }}"
    NOISEPORT_FRONTEND_HOST: "{{ noiseport_frontend_host }}"
    NOISEPORT_ALLOWED_HOSTS: "{{ noiseport_allowed_hosts | join(',') }}"
    NOISEPORT_SQLITE_PATH: "{{ noiseport_sqlite_path }}"
    NOISEPORT_STATIC_ROOT: "{{ noiseport_static_root }}"
    NOISEPORT_MEMCACHED_LOCATION: "{{ noiseport_memcached_location }}"
    NOISEPORT_DEFAULT_FROM_EMAIL: "{{ noiseport_default_from_email }}"

- name: Enable and start noiseport service
  systemd:
    daemon_reload: true
    name: noiseport
    state: started
    enabled: true

- name: Enable and start noiseport hourly timer
  systemd:
    daemon_reload: true
    name: noiseport-run-hourly.timer
    state: started
    enabled: true

- name: Verify Noiseport healthcheck
  uri:
    url: "http://{{ noiseport_bind_host }}:{{ noiseport_bind_port }}/health/"
    return_content: true
    status_code: 200
```

## 5. Add group vars for `m6_noisebridge_net`

Create `group_vars/m6_noisebridge_net/noiseport.yml` in the `infrastructure` repo:

```yaml
---
noiseport_repo: https://github.com/noisebridge/noiseport
noiseport_version: c20c1d460ba4f331a903a7d54d5b9ac76c615127

noiseport_public_host: noiseport-staging.noisebridge.net
noiseport_api_host: noiseport-staging.noisebridge.net
noiseport_frontend_host: noiseport-staging.noisebridge.net
noiseport_allowed_hosts:
  - noiseport-staging.noisebridge.net
  - localhost

noiseport_install_dir: /srv/noiseport
noiseport_venv_dir: /srv/noiseport/venv
noiseport_app_dir: /srv/noiseport/current
noiseport_data_dir: /var/lib/noiseport
noiseport_sqlite_path: /var/lib/noiseport/db.sqlite3
noiseport_static_root: /var/lib/noiseport/static
noiseport_memcached_location: 127.0.0.1:11211

noiseport_bind_host: 127.0.0.1
noiseport_bind_port: 8000
noiseport_user: noiseport
noiseport_group: noiseport
noiseport_python_interpreter: python3.8
noiseport_default_from_email: Noiseport <noiseport@example.invalid>
```

Create `group_vars/m6_noisebridge_net/noiseport-vault.yml` in the `infrastructure` repo:

```yaml
---
noiseport_django_secret_key: "replace-me"
noiseport_admin_random: "replace-me"
noiseport_ipn_random: ""
```

Encrypt it:

```sh
cd /path/to/infrastructure
ansible-vault encrypt group_vars/m6_noisebridge_net/noiseport-vault.yml
```

## 6. Enable the role in `site.yml`

Edit `site.yml` in the `infrastructure` repo and update the `m6_noisebridge_net` role list to include `memcached` and `noiseport`:

```yaml
- name: Misc server SCL
  hosts: m6_noisebridge_net
  become: true
  become_method: ansible.builtin.sudo
  tags: [m6_noisebridge_net]
  roles:
    - { role: caddy, tags: ["caddy"] }
    - { role: memcached, tags: ["memcached"] }
    - { role: noiseport, tags: ["noiseport"] }
    - { role: library-org, tags: ["library-org"] }
    - { role: stuff-org, tags: ["stuff-org"] }
```

## 7. Add a Caddy vhost

Append this block to `templates/caddy/m6/Caddyfile.j2` in the `infrastructure` repo:

```caddy
{{ noiseport_public_host }} {
	log {
		output file "{{ caddy_log_dir }}/{{ noiseport_public_host }}.log" {
			{{ noisebridge_caddy_log_roll }}
		}
		{{ noisebridge_caddy_log_filter }}
	}
	{{ noisebridge_caddy_secure_header }}
	reverse_proxy {{ noiseport_bind_host }}:{{ noiseport_bind_port }}
}
```

## 8. Validate before first real host deploy

### App-repo local smoke

From the `noiseport` repo root:

```sh
scripts/check_ansible_smoke.sh
```

If `ansible` is not installed locally, use a disposable container:

```sh
docker run --rm -it \
  -v "$PWD":/work \
  -w /work \
  python:3.12-slim bash -lc '
    pip install --no-cache-dir ansible-core pyyaml jinja2 &&
    ./scripts/check_ansible_smoke.sh
  '
```

### Infra-repo syntax check

From the `infrastructure` repo root:

```sh
ansible-playbook --syntax-check site.yml --limit m6_noisebridge_net
```

If the repo requires vault access during parsing, use the same vault password flow you already use for other services in that repo.

## 9. Run the deploy

From the `infrastructure` repo root:

```sh
ansible-playbook site.yml --limit m6_noisebridge_net -t memcached,noiseport,caddy
```

## 10. Post-deploy checks

Run on the target host or through Ansible:

```sh
systemctl status noiseport
systemctl status noiseport-run-hourly.timer
curl http://127.0.0.1:8000/health/
```

Expected backend health response:

```json
{"status":"ok","app_version":12}
```

## App contract consumed by the infra role

These instructions match the current app behavior and templates.

- Python runtime: Python 3.8
- backend install: `pip install 'pip<24' 'setuptools<58' wheel && pip install -r apiserver/requirements.txt`
- backend migrate: `python manage.py migrate --noinput`
- backend check: `python manage.py check`
- backend start: `gunicorn apiserver.wsgi:application --bind 127.0.0.1:<port>`
- healthcheck: `GET /health/`
- runtime env file keys:
  - `NOISEPORT_PUBLIC_HOST`
  - `NOISEPORT_API_HOST`
  - `NOISEPORT_FRONTEND_HOST`
  - `NOISEPORT_ALLOWED_HOSTS`
  - `NOISEPORT_SQLITE_PATH`
  - `NOISEPORT_STATIC_ROOT`
  - `NOISEPORT_MEMCACHED_LOCATION`
  - `NOISEPORT_DEFAULT_FROM_EMAIL`
- vault-backed `secrets.py` keys required by the template:
  - `noiseport_django_secret_key`
  - `noiseport_admin_random`
  - `noiseport_ipn_random`

## Known first blockers to check

- `python3.8` and `python3.8-venv` must exist as installable packages on the target host.
- The host must allow Caddy to bind the approved public hostname.
- The vault file must be encrypted and available to the deploy operator.

## Out of scope for this document

- real DNS changes
- real TLS policy
- production secrets values
- production database migration off SQLite
- adding a separate frontend deploy service
- app dependency upgrades or Django modernization
