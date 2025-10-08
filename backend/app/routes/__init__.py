"""Blueprint registration for application routes."""
from __future__ import annotations

from flask import Blueprint, Flask

from .auth import auth_bp
from .internetbs import internetbs_bp
from .health import health_bp


def register_blueprints(app: Flask) -> None:
    """Register all blueprints with the Flask application."""
    api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")

    api_v1.register_blueprint(health_bp)
    api_v1.register_blueprint(auth_bp)
    api_v1.register_blueprint(internetbs_bp)

    app.register_blueprint(api_v1)
