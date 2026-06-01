# Noiseport

Noiseport is Noisebridge's fork of Spaceport, Calgary Protospace's member portal. It tracks membership, courses, training, access cards, and more.

Live: TBD

## Documentation

[docs/README.md](docs/README.md)

Deployment and local runtime notes:

- [docs/dev_apiserver.md](docs/dev_apiserver.md)
- [docs/dev_webclient.md](docs/dev_webclient.md)
- [docs/dev_running.md](docs/dev_running.md)
- [docs/deploy/README.md](docs/deploy/README.md)
- [docs/deploy/deployment_verification.md](docs/deploy/deployment_verification.md)
- [docs/deploy/noisebridge_infra_changes.md](docs/deploy/noisebridge_infra_changes.md)

## Development Setup

[docs/dev_apiserver.md](docs/dev_apiserver.md)

Backend dependencies are installed with `uv` from `apiserver/pyproject.toml` and `apiserver/uv.lock`.

Frontend dependencies are installed with Yarn from `webclient/package.json` and `webclient/yarn.lock`.

For a local Docker Compose smoke run:

```sh
cp .env.example .env
docker compose up --build
```

The backend runs on `http://127.0.0.1:8000/` and the web client runs on `http://127.0.0.1:3001/`.

Useful checks:

```sh
docker compose exec backend uv run python manage.py check
docker compose exec backend uv run python manage.py migrate --run-syncdb --noinput
docker compose exec backend uv run python manage.py test
curl http://127.0.0.1:8000/health/
docker compose down -v
```

Docker Compose is for local development and verification. Noisebridge production deployment is expected to be handled through the separate infrastructure repository.

## License

This program is free and open-source software licensed under the GNU Affero General Public License. Please see the `LICENSE` file for details.

That means you have the right to study, change, and distribute the software and source code to anyone and for any purpose. You deserve these rights.

## Acknowledgements

Thanks to the Protospace Portal Committee.

Thanks to Emrah for lockout certification code, Pat for LDAP code, Murray for the blank member form PDF, and Kent for a ton of features.

Thanks to all the devs behind Python, Django, DRF, Node, React, Quill, and Bleach.
