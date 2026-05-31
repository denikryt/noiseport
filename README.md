# Noiseport

Noiseport is Noisebridge's fork of Spaceport, Calgary Protospace's member portal. It tracks membership, courses, training, access cards, and related member operations.

This checkout contains the upgraded backend/frontend runtime stack. The deployment baseline is revalidated against that stack so later infra work can use the same install, migrate, test, start, and healthcheck contract.

## Documentation

- [docs/README.md](docs/README.md)
- [API server development](docs/dev_apiserver.md)
- [Web client development](docs/dev_webclient.md)
- [Running the local setup](docs/dev_running.md)
- [Deploy notes index](docs/deploy/README.md)
- [Noisebridge infrastructure notes](docs/deploy/noisebridge_infra_changes.md)
- [Deployment verification](docs/deploy/deployment_verification.md)

## Local Docker Compose bootstrap

Copy the environment example and start the baseline stack:

```sh
cp .env.example .env
docker compose up --build
```

The backend runs on `http://127.0.0.1:8000/` and the web client runs on `http://127.0.0.1:3001/`.

Useful commands:

```sh
docker compose exec backend uv run python manage.py check
docker compose exec backend uv run python manage.py migrate --noinput
docker compose exec backend uv run python manage.py test
curl http://127.0.0.1:8000/health/
docker compose down -v
```

Docker Compose is a local/dev reproducibility path, not the final Noisebridge production architecture.

## License

This program is free and open-source software licensed under the GNU Affero General Public License. Please see the `LICENSE` file for details.
