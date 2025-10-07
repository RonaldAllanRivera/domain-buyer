"""Base provider client definitions."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class ProviderClient(ABC):
    """Abstract base class for provider clients."""

    def __init__(self, **credentials: Any) -> None:
        self.credentials = credentials

    @abstractmethod
    def health_check(self) -> bool:
        """Verify that the provider credentials are valid."""

    @abstractmethod
    def describe(self) -> dict[str, Any]:
        """Return metadata about the client (provider name, scopes, etc.)."""
