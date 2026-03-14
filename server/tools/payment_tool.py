from services.pine_labs_client import PineLabsClient


def create_payment_link(amount: float, merchant: str) -> dict:
    client = PineLabsClient()
    return client.create_payment_link(amount=amount, merchant=merchant)
