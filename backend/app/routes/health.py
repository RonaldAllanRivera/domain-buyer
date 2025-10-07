"""Health check endpoints."""
from __future__ import annotations

from flask import Blueprint

health_bp = Blueprint("health", __name__, url_prefix="/health" )


@health_bp.get("/")
def health() -> dict[str, str]:
    """Return application health status."""
    return {"status": "ok"}
