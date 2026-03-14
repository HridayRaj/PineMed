"""LangChain tools for the orchestrator agent.

Tools are deterministic Python functions that perform business logic
and call external services (Pine Labs) through the existing server service.
"""
from typing import List, Dict, Any
import json

try:
    from langchain.tools import tool
except Exception:  # pragma: no cover - langchain may not be installed
    def tool(func=None, *args, **kwargs):
        def _wrap(f):
            return f

        if func:
            return _wrap(func)
        return _wrap

from server.services import pinelabs_service


@tool
def search_pharmacies(medicine_name: str) -> str:
    """Search pharmacies offering the given medicine and return JSON list.

    Returns a JSON string to ensure the LLM receives a clear structure.
    The data is deterministic and mocked for the hackathon.
    """
    # for deterministic demo keep a small sample; the orchestrator can call
    # server.tools.pharmacy_tool directly if needed in future.
    data = [
        {"pharmacy": "PharmEasy", "price": 200},
        {"pharmacy": "Netmeds", "price": 180},
    ]
    return json.dumps(data)


@tool
def choose_best_pharmacy(pharmacy_list: str) -> str:
    """Select the cheapest pharmacy from the JSON list and return JSON."""
    try:
        items = json.loads(pharmacy_list)
    except Exception:
        items = []
    if not items:
        return json.dumps({})
    best = min(items, key=lambda x: x.get("price", float("inf")))
    return json.dumps(best)


@tool
def create_one_time_payment(order_id: str, amount: int) -> str:
    """Create a one-time checkout via Pine Labs and return checkout URL."""
    resp = pinelabs_service.create_one_time_payment(order_id=order_id, amount=amount)
    return resp.get("payment_url") or resp.get("transaction_id") or json.dumps(resp)


@tool
def create_autopay_mandate(user_id: str, amount: int) -> str:
    """Request an autopay mandate and return approval URL."""
    resp = pinelabs_service.create_autopay_mandate(user_id=user_id, amount=amount, frequency="30")
    return resp.get("approval_url") or resp.get("mandate_id") or json.dumps(resp)


@tool
def charge_autopay_mandate(mandate_id: str, amount: int) -> str:
    """Charge an existing mandate via Pine Labs and return transaction id."""
    resp = pinelabs_service.charge_autopay_mandate(mandate_id=mandate_id, amount=amount)
    return resp.get("transaction_id") or json.dumps(resp)
