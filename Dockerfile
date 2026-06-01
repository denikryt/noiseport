# Local/dev bootstrap for the upgraded Noiseport stack.
# Production Noisebridge hosting is still expected to use the infra repo's
# Ansible/systemd/Caddy path unless maintainers choose containers explicitly.

FROM python:3.13-slim AS backend

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    UV_LINK_MODE=copy

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        git \
        libffi-dev \
        libjpeg-dev \
        zlib1g-dev \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir uv

COPY apiserver /app/apiserver
WORKDIR /app/apiserver
RUN mkdir -p /app/apiserver/data \
    && test -f apiserver/secrets.py || cp apiserver/secrets.py.example apiserver/secrets.py \
    && uv sync --frozen

EXPOSE 8000
CMD ["uv", "run", "gunicorn", "apiserver.wsgi:application", "--bind", "0.0.0.0:8000"]


FROM node:20-bullseye AS frontend

WORKDIR /app/webclient
RUN corepack enable && corepack prepare yarn@1.22.19 --activate
COPY webclient/package.json webclient/yarn.lock /app/webclient/
RUN yarn install --frozen-lockfile
COPY webclient /app/webclient

EXPOSE 3000
CMD ["yarn", "start"]
