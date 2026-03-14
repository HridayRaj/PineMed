from typing import List, Dict


def choose_best_pharmacy(pharmacies: List[Dict], insurance: Dict) -> Dict:
    if not pharmacies:
        return {"pharmacy": "unknown", "price": 0, "delivery_days": 0}

    discount = insurance.get("discount", 0) if insurance.get("covered") else 0

    def effective(p):
        return p["price"] - discount

    sorted_ph = sorted(pharmacies, key=lambda p: (effective(p), p.get("delivery_days", 99)))
    best = sorted_ph[0]
    best["price"] = best["price"] - (discount if discount else 0)
    return best
