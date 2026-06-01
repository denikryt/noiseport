# Auth Server

Runs on Protospace's webhost and passes credentials around.

Exposes a REST API to Spaceport that allows setting wiki, etc passwords.

## Setup

Basically the exact same as:

https://docs.my.protospace.ca/ldap.html


## Local development

The modern authserver dependency workflow uses `uv`:

```bash
uv sync --frozen
cp secrets.py.example secrets.py
uv run python server.py
```

Smoke-check without starting the server:

```bash
uv run python -m py_compile server.py auth_functions.py log.py
uv run python - <<'PY'
import server
print(server.app.name)
PY
```

`requirements.txt` is kept for transition compatibility while the project moves to `uv`/`pyproject.toml`. Do not commit `secrets.py`.

## License

This program is free and open-source software licensed under the MIT License. Please see the `LICENSE` file for details.

That means you have the right to study, change, and distribute the software and source code to anyone and for any purpose. You deserve these rights.
