class PineLabsClient:
    def __init__(self):
        pass

    def create_payment_link(self, amount: float, merchant: str) -> dict:
        url = f"https://pine.example/checkout?merchant={merchant}&amount={amount}"
        return {"payment_url": url}
