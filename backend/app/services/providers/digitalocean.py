"""DigitalOcean provider client stub."""
from __future__ import annotations

from typing import Any

from .base import ProviderClient


class DigitalOceanClient(ProviderClient):
    """Stubbed DigitalOcean API client."""

    name = "digitalocean"

    def health_check(self) -> bool:
        return bool(self.credentials.get("token"))

    def describe(self) -> dict[str, Any]:
        return {
            "provider": self.name,
            "requires": ["DIGITALOCEAN_TOKEN"],
        }
