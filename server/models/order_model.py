from pydantic import BaseModel
from typing import Optional


class ChatRequest(BaseModel):
    user_message: str
    recurring: bool = False
    recurring_date: Optional[str] = None


class ChatResponse(BaseModel):
    medicine: str
    selected_pharmacy: str
    price: float
    payment_link: str


class Order(BaseModel):
    id: str
    medicine: str
    pharmacy: str
    price: float
    payment_link: str
    status: str
    recurring: bool = False
    recurring_date: Optional[str] = None


class Subscription(Order):
    pass
