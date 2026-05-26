# Phase 1 local/dev bootstrap for the current checkout.
# This intentionally uses the old runtime stack instead of upgrading dependencies.

FROM python:3.8-bullseye AS backend

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        git \
        libffi-dev \
        libjpeg-dev \
        zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

COPY apiserver/requirements.txt /app/apiserver/requirements.txt
RUN python -m pip install 'pip<24' 'setuptools<58' wheel \
    && python -m pip install -r /app/apiserver/requirements.txt

COPY apiserver /app/apiserver
WORKDIR /app/apiserver
RUN mkdir -p /app/apiserver/data \
    && test -f apiserver/secrets.py || cp apiserver/secrets.py.example apiserver/secrets.py

EXPOSE 8000
CMD ["gunicorn", "apiserver.wsgi:application", "--bind", "0.0.0.0:8000"]


FROM node:14-bullseye AS frontend

WORKDIR /app/webclient
RUN npm install --global yarn@1.22.22
COPY webclient/package.json webclient/yarn.lock /app/webclient/
RUN yarn install --frozen-lockfile
COPY webclient /app/webclient

EXPOSE 3000
CMD ["yarn", "start"]
