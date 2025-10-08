"""InternetBS domain routes: availability check and ordering."""
from __future__ import annotations

import os
from typing import Any, Dict

from flask import Blueprint, jsonify, request

from ..services.providers.internetbs import InternetBSClient

internetbs_bp = Blueprint("internetbs", __name__, url_prefix="/internetbs")


def _client() -> InternetBSClient:
    return InternetBSClient(
        api_key=os.getenv("INTERNET_BS_API_KEY"),
        password=os.getenv("INTERNET_BS_PASSWORD"),
        base_url=os.getenv("INTERNET_BS_BASE_URL", "https://api.internet.bs"),
    )


@internetbs_bp.get("/availability")
def check_availability():
    domain = request.args.get("domain", type=str)
    if not domain:
        return jsonify({"error": "Missing 'domain' query parameter"}), 400

    client = _client()
    try:
        result = client.check_availability(domain)
        return jsonify(result)
    except Exception as exc:  # pragma: no cover - simplify error surface
        return jsonify({"error": str(exc)}), 502


@internetbs_bp.post("/order")
def order_domain():
    payload: Dict[str, Any] = request.get_json(silent=True) or {}

    domain = (payload.get("domain") or "").strip()
    if not domain:
        return jsonify({"error": "Field 'domain' is required"}), 400

    # Defaults requested: 1-year, private WHOIS FULL, prepaid funds
    period = payload.get("period", "1Y")
    private_whois = payload.get("private_whois", "FULL")
    registrar_lock = payload.get("registrar_lock")
    currency = payload.get("currency", "USD")
    auto_renew = payload.get("auto_renew")
    nameservers = payload.get("nameservers") or []

    contacts = payload.get("contacts") or {}
    # If registrant is explicitly provided, perform light validation; otherwise
    # allow omission so InternetBS defaults/templates can apply.
    if "registrant" in contacts:
        registrant = contacts.get("registrant") or {}
        required_fields = [
            "first_name",
            "last_name",
            "email",
            "phone",
            "address1",
            "city",
            "postal_code",
            "country_code",
        ]
        missing = [f for f in required_fields if not str(registrant.get(f) or "").strip()]
        if missing:
            return (
                jsonify(
                    {
                        "error": "Missing registrant contact fields",
                        "missing": missing,
                        "hint": "Either omit contacts entirely to use InternetBS defaults or provide the required registrant fields.",
                    }
                ),
                400,
            )

    client = _client()
    try:
        result = client.order_domain(
            domain=domain,
            currency=currency,
            period=period,
            private_whois=private_whois,
            registrar_lock=registrar_lock,
            nameservers=nameservers,
            contacts=contacts,
            auto_renew=auto_renew,
        )
        return jsonify(result)
    except Exception as exc:  # pragma: no cover
        return jsonify({"error": str(exc)}), 502
