"""InternetBS provider client stub."""
from __future__ import annotations

from typing import Any

from .base import ProviderClient


class InternetBSClient(ProviderClient):
    """Stubbed InternetBS API client."""

    name = "internetbs"

    def health_check(self) -> bool:
        return bool(self.credentials.get("api_key") and self.credentials.get("password"))

    def describe(self) -> dict[str, Any]:
        return {
            "provider": self.name,
            "requires": ["INTERNET_BS_API_KEY", "INTERNET_BS_PASSWORD"],
        }
