import json
from pathlib import Path
from typing import List, Dict


def _mock_data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "mock_data"


def _load_pharmacies() -> List[Dict]:
    d = _mock_data_dir()
    results: List[Dict] = []
    if not d.exists():
        return results

    for p in d.glob("*.json"):
        try:
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    results.extend(data)
                elif isinstance(data, dict):
                    results.append(data)
        except Exception:
            # ignore malformed files and continue
            continue

    return results


def search_pharmacies(medicine: str) -> List[Dict]:
    all_ph = _load_pharmacies()
    q = medicine.strip().lower()
    results: List[Dict] = []
    for p in all_ph:
        med = p.get("medicine", "")
        if not med:
            continue
        if q in med.lower():
            results.append(
                {
                    "pharmacy": p.get("name"),
                    "medicine": med,
                    "price": p.get("price"),
                    "delivery_days": p.get("delivery_days", 2),
                }
            )

    # optional: sort by price if price present
    try:
        results.sort(key=lambda r: (r.get("price") is None, r.get("price", 0)))
    except Exception:
        pass

    return results
