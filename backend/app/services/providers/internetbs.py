"""InternetBS provider client implementation."""
from __future__ import annotations

import logging
from typing import Any, Dict, Iterable

import requests

from .base import ProviderClient


log = logging.getLogger(__name__)


class InternetBSClient(ProviderClient):
    """Minimal InternetBS API client.

    Notes
    -----
    - Uses JSON responses via ``ResponseFormat=JSON``.
    - Availability: ``GET /Domain/Check``.
    - Order: ``GET /Domain/Create`` (1-year by default, private WHOIS FULL, prepaid funds).
    - This implementation targets common parameters documented publicly and in community SDKs.
    """

    name = "internetbs"

    def __init__(self, **credentials: Any) -> None:
        super().__init__(**credentials)
        self.base_url: str = credentials.get("base_url", "https://api.internet.bs")
        self.api_key: str | None = credentials.get("api_key")
        self.password: str | None = credentials.get("password")

    def _base_params(self) -> Dict[str, str]:
        if not (self.api_key and self.password):
            raise ValueError("InternetBS credentials are missing: api_key/password")
        return {
            "ApiKey": self.api_key,
            "Password": self.password,
            "ResponseFormat": "JSON",
        }

    # ----------------------------- Public API ----------------------------- #
    def health_check(self) -> bool:
        return bool(self.api_key and self.password)

    def describe(self) -> dict[str, Any]:
        return {
            "provider": self.name,
            "requires": ["INTERNET_BS_API_KEY", "INTERNET_BS_PASSWORD"],
            "base_url": self.base_url,
        }

    def check_availability(self, domain: str) -> dict[str, Any]:
        """Check if a domain is available.

        Returns a dict with: { available: bool, status: str, raw: dict }
        """
        params = {"Domain": domain, **self._base_params()}
        url = f"{self.base_url}/Domain/Check"
        log.debug("InternetBS Domain Check: %s params=%s", url, params)
        res = requests.get(url, params=params, timeout=20)
        res.raise_for_status()
        data = res.json()

        # API typically returns status AVAILABLE/UNAVAILABLE/FAILURE
        status = (data.get("status") or data.get("Status") or "").upper()
        available = status == "AVAILABLE" or bool(data.get("available"))
        return {"available": available, "status": status, "raw": data}

    def order_domain(
        self,
        *,
        domain: str,
        currency: str = "USD",
        period: str = "1Y",
        private_whois: str = "FULL",
        registrar_lock: str | None = None,
        nameservers: Iterable[str] | None = None,
        contacts: Dict[str, Dict[str, str]] | None = None,
        auto_renew: bool | None = None,
    ) -> dict[str, Any]:
        """Order a domain using prepaid funds.

        Parameters mirror common InternetBS semantics. Contacts should be a mapping
        for roles (registrant/admin/billing/technical) with standard fields like
        first_name, last_name, email, phone, address1, city, postal_code, country_code.
        Missing secondary roles are auto-filled from registrant.
        """
        params: Dict[str, Any] = {
            **self._base_params(),
            "Domain": domain,
            "Currency": currency,
            # Period vs Years: support both to maximize compatibility
            "Period": period,
            "Years": "1" if period.upper() == "1Y" else None,
            "PrivateWhois": private_whois,  # e.g. FULL
            "PaymentMethod": "PREPAID",
        }
        if registrar_lock:
            params["RegistrarLock"] = registrar_lock
        if auto_renew is not None:
            params["AutoRenew"] = "true" if auto_renew else "false"

        # Nameservers
        if nameservers:
            for idx, host in enumerate(list(nameservers)[:10], start=1):
                params[f"Nameserver{idx}"] = host

        # Contacts: inject ONLY roles explicitly provided so that
        # InternetBS account defaults/templates can apply to missing roles.
        contacts = contacts or {}
        if "registrant" in contacts:
            _inject_contact(params, "Registrant", contacts["registrant"])
        if "admin" in contacts:
            _inject_contact(params, "Admin", contacts["admin"])
        if "billing" in contacts:
            _inject_contact(params, "Billing", contacts["billing"])
        if "technical" in contacts:
            _inject_contact(params, "Technical", contacts["technical"])

        url = f"{self.base_url}/Domain/Create"
        log.debug("InternetBS Domain Create: %s params=%s", url, {k: v for k, v in params.items() if k not in {"Password", "ApiKey"}})
        # InternetBS commonly uses GET; keep GET for compatibility.
        res = requests.get(url, params={k: v for k, v in params.items() if v is not None}, timeout=30)
        res.raise_for_status()
        data = res.json()

        status = (data.get("status") or data.get("Status") or "").upper()
        if status not in {"SUCCESS", "OK"}:
            # Surface API errors if present
            message = data.get("message") or data.get("error") or "Domain order failed"
            raise ValueError(f"InternetBS order error: {message}")

        return {
            "status": status,
            "transaction_id": data.get("transaction_id") or data.get("TransactionId"),
            "total_price": data.get("total_price") or data.get("TotalPrice"),
            "raw": data,
        }


def _inject_contact(params: Dict[str, Any], role: str, c: Dict[str, str]) -> None:
    """Map a generic contact dict into InternetBS parameter names for a role.

    Expected contact keys: first_name, last_name, org (optional), email,
    phone, address1, address2 (opt), city, state (opt), postal_code, country_code.
    """
    prefix = role  # e.g. Registrant
    mapping = {
        f"{prefix}_FirstName": c.get("first_name"),
        f"{prefix}_LastName": c.get("last_name"),
        f"{prefix}_Organisation": c.get("org"),
        f"{prefix}_Email": c.get("email"),
        f"{prefix}_PhoneNumber": c.get("phone"),
        f"{prefix}_Address1": c.get("address1"),
        f"{prefix}_Address2": c.get("address2"),
        f"{prefix}_City": c.get("city"),
        f"{prefix}_StateProvince": c.get("state"),
        f"{prefix}_PostalCode": c.get("postal_code"),
        f"{prefix}_CountryCode": c.get("country_code"),
    }
    params.update({k: v for k, v in mapping.items() if v})
