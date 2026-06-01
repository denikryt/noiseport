#!/usr/bin/env python3
"""Render Noiseport deployment templates with sample non-secret variables."""

from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent
VARS_PATH = BASE_DIR / "sample_vars" / "noiseport.yml"
TEMPLATE_DIR = BASE_DIR / "templates"

with VARS_PATH.open() as f:
    variables = yaml.safe_load(f)

output_dir = Path(variables["noiseport_output_dir"])
output_dir.mkdir(parents=True, exist_ok=True)

env = Environment(loader=FileSystemLoader(str(BASE_DIR)), autoescape=False)

artifacts = [
    ("templates/noiseport.env.j2", "noiseport.env", 0o600),
    ("templates/noiseport.secrets.py.j2", "secrets.py", 0o600),
    ("templates/noiseport.service.j2", "noiseport.service", 0o644),
    ("templates/noiseport-run-hourly.service.j2", "noiseport-run-hourly.service", 0o644),
    ("templates/Caddyfile.j2", "Caddyfile", 0o644),
]

for template_name, destination_name, mode in artifacts:
    rendered = env.get_template(template_name).render(**variables)
    destination = output_dir / destination_name
    destination.write_text(rendered)
    destination.chmod(mode)
    print(destination)
