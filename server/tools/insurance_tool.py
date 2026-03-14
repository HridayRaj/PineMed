from typing import Dict


def check_insurance(medicine: str) -> Dict:
    m = medicine.lower()
    if "metformin" in m:
        return {"covered": True, "discount": 20}
    return {"covered": False, "discount": 0}
