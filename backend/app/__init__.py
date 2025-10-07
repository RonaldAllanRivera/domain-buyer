"""Flask application factory and extension registration."""
from __future__ import annotations

import logging
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from .config import get_config
from .extensions import cors, db
from .routes import register_blueprints

BASE_DIR = Path(__file__).resolve().parents[2]


def create_app(config_name: str | None = None) -> Flask:
    """Application factory pattern for creating the Flask app instance."""
    load_dotenv(BASE_DIR / ".env", override=False)

    app = Flask(__name__)
    app.config.from_object(get_config(config_name))

    configure_logging(app)
    register_extensions(app)
    register_blueprints(app)

    return app


def configure_logging(app: Flask) -> None:
    """Configure basic logging for the application."""
    log_level = app.config.get("LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level))


def register_extensions(app: Flask) -> None:
    """Initialize Flask extensions."""
    db.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})
