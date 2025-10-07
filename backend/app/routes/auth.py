"""Authentication endpoints (placeholder)."""
from __future__ import annotations

from flask import Blueprint, jsonify, request

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.post("/login")
def login() -> tuple[dict[str, str], int]:
    """Handle login requests (placeholder implementation)."""
    payload = request.get_json(silent=True) or {}
    username = payload.get("username", "test-user")
    return jsonify({"message": "Login stub", "user": username}), 200
