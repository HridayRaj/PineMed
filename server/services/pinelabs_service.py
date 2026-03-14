import os
import time
from typing import Optional, Dict, Any

import requests

# Configuration via environment variables
PINE_TOKEN_URL = os.getenv("PINE_TOKEN_URL")
PINE_CLIENT_ID = os.getenv("PINE_CLIENT_ID")
PINE_CLIENT_SECRET = os.getenv("PINE_CLIENT_SECRET")

# Affordability / payment endpoints (set these to the correct MCP endpoints)
PINE_CREATE_ORDER_URL = os.getenv("PINE_CREATE_ORDER_URL")
PINE_CREATE_MANDATE_URL = os.getenv("PINE_CREATE_MANDATE_URL")
PINE_CHARGE_MANDATE_URL = os.getenv("PINE_CHARGE_MANDATE_URL")


_token_cache: Dict[str, Any] = {"access_token": None, "expires_at": 0}


class PineLabsError(Exception):
    pass


def _get_access_token() -> str:
    """Fetch an access token from Pine Labs and cache it briefly.

    Requires environment variables `PINE_TOKEN_URL`, `PINE_CLIENT_ID`, `PINE_CLIENT_SECRET`.
    """
    if not PINE_TOKEN_URL or not PINE_CLIENT_ID or not PINE_CLIENT_SECRET:
        raise PineLabsError("Pine Labs token configuration missing (set PINE_TOKEN_URL, PINE_CLIENT_ID, PINE_CLIENT_SECRET)")

    now = int(time.time())
    if _token_cache["access_token"] and _token_cache["expires_at"] > now + 30:
        return _token_cache["access_token"]

    try:
        resp = requests.post(
            PINE_TOKEN_URL,
            data={"grant_type": "client_credentials", "client_id": PINE_CLIENT_ID, "client_secret": PINE_CLIENT_SECRET},
            timeout=10,
        )
    except requests.RequestException as e:
        raise PineLabsError(f"token request failed: {e}")

    if resp.status_code != 200:
        raise PineLabsError(f"token request failed: {resp.status_code} {resp.text}")

    data = resp.json()
    token = data.get("access_token") or data.get("token")
    expires_in = int(data.get("expires_in", 300))
    if not token:
        raise PineLabsError(f"token response missing access_token: {data}")

    _token_cache["access_token"] = token
    _token_cache["expires_at"] = now + expires_in
    return token


def _post(url: str, payload: dict) -> dict:
    token = _get_access_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    try:
        r = requests.post(url, json=payload, headers=headers, timeout=15)
        r.raise_for_status()
        return r.json()
    except requests.HTTPError as e:
        # try to return JSON error body when available
        try:
            err = r.json()
        except Exception:
            err = r.text
        raise PineLabsError(f"HTTP error: {e}; body: {err}")
    except requests.RequestException as e:
        raise PineLabsError(f"request failed: {e}")


def create_one_time_payment(order_id: str, amount: float, description: Optional[str] = None) -> Dict[str, Any]:
    """Create a one-time payment/order in Pine Labs and return a checkout/payment URL or transaction id.

    This calls the affordability-suite order/create MCP endpoint. Configure target URL via `PINE_CREATE_ORDER_URL`.
    """
    if not PINE_CREATE_ORDER_URL:
        raise PineLabsError("PINE_CREATE_ORDER_URL not configured")

    payload = {
        "merchant_order_id": order_id,
        "order_amount": {"value": amount, "currency": "INR"},
        "description": description or "One-time purchase",
    }

    resp = _post(PINE_CREATE_ORDER_URL, payload)

    # common response fields across Pine Labs endpoints vary; try common keys
    payment_url = resp.get("payment_url") or resp.get("checkout_url") or resp.get("redirect_url")
    transaction_id = resp.get("transaction_id") or resp.get("order_id")

    return {"payment_url": payment_url, "transaction_id": transaction_id, "raw": resp}


def create_autopay_mandate(user_id: str, amount: float, frequency: str) -> Dict[str, Any]:
    """Create an autopay mandate (recurring payment authorization).

    Configure target URL via `PINE_CREATE_MANDATE_URL`.
    Returns the `mandate_id` or full response.
    """
    if not PINE_CREATE_MANDATE_URL:
        raise PineLabsError("PINE_CREATE_MANDATE_URL not configured")

    payload = {
        "user_id": user_id,
        "mandate_amount": {"value": amount, "currency": "INR"},
        "frequency": frequency,
    }

    resp = _post(PINE_CREATE_MANDATE_URL, payload)
    mandate_id = resp.get("mandate_id") or resp.get("id")
    approval_url = resp.get("approval_url") or resp.get("mandate_url") or resp.get("redirect_url") or resp.get("checkout_url")
    return {"mandate_id": mandate_id, "approval_url": approval_url, "raw": resp}


def charge_autopay_mandate(mandate_id: str, amount: float) -> Dict[str, Any]:
    """Charge an existing autopay mandate. Configure `PINE_CHARGE_MANDATE_URL`.

    Returns a transaction id or the raw response.
    """
    if not PINE_CHARGE_MANDATE_URL:
        raise PineLabsError("PINE_CHARGE_MANDATE_URL not configured")

    payload = {"mandate_id": mandate_id, "amount": {"value": amount, "currency": "INR"}}
    resp = _post(PINE_CHARGE_MANDATE_URL, payload)
    transaction_id = resp.get("transaction_id") or resp.get("payment_id")
    return {"transaction_id": transaction_id, "raw": resp}


__all__ = [
    "create_one_time_payment",
    "create_autopay_mandate",
    "charge_autopay_mandate",
    "PineLabsError",
]
