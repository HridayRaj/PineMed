from typing import Optional

from tools.pharmacy_tool import search_pharmacies
from tools.insurance_tool import check_insurance
from tools.decision_tool import choose_best_pharmacy
from tools.payment_tool import create_payment_link


def extract_medicine(user_message: str) -> str:
    parts = user_message.strip().split()
    if len(parts) <= 1:
        return user_message
    if "refill" in user_message.lower():
        return parts[-1]
    return user_message


def process_chat(user_message: str, recurring: bool = False, recurring_date: Optional[str] = None) -> dict:
    medicine = extract_medicine(user_message)

    pharmacies = search_pharmacies(medicine)
    insurance = check_insurance(medicine)
    selected = choose_best_pharmacy(pharmacies, insurance)

    payment = create_payment_link(amount=selected["price"], merchant=selected["pharmacy"])

    order = {
        "id": f"ord_{selected['pharmacy']}_{int(selected['price'])}",
        "medicine": medicine,
        "pharmacy": selected["pharmacy"],
        "price": selected["price"],
        "payment_link": payment["payment_url"],
        "status": "pending",
        "recurring": recurring,
        "recurring_date": recurring_date,
    }

    return {
        "medicine": medicine,
        "selected_pharmacy": selected["pharmacy"],
        "price": selected["price"],
        "payment_link": payment["payment_url"],
        "order": order,
    }
