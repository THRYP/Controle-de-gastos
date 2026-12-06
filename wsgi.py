"""Ponto de entrada WSGI para deploy em produção (ex.: Gunicorn)."""

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Em produção WSGI (ex.: Gunicorn) a aplicação fica atrás de proxy reverso
os.environ.setdefault("TRUST_PROXY", "true")

from app import app as application  # noqa: E402
