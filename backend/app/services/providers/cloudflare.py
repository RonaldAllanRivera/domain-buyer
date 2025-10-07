"""Cloudflare provider client stub."""
from __future__ import annotations

from typing import Any

from .base import ProviderClient


class CloudflareClient(ProviderClient):
    """Stubbed Cloudflare API client."""

    name = "cloudflare"

    def health_check(self) -> bool:
        token = self.credentials.get("api_token")
        account = self.credentials.get("account_id")
        return bool(token and account)

    def describe(self) -> dict[str, Any]:
        return {
            "provider": self.name,
            "requires": ["CLOUDFLARE_API_TOKEN", "CLOUDFLARE_ACCOUNT_ID"],
        }
