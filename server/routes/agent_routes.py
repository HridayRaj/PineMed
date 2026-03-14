from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from services import db_service, pinelabs_service
from tools.pharmacy_tool import search_pharmacies
from tools.decision_tool import choose_best_pharmacy

router = APIRouter()


class AgentCreateRequest(BaseModel):
    user_id: str
    medicine_name: str


class AgentCreateResponse(BaseModel):
    order_id: str
    pharmacy: str
    price: float
    checkout_url: str


@router.post("/orders/agent-create", response_model=AgentCreateResponse)
def agent_create(req: AgentCreateRequest, db: Session = Depends(db_service.get_db)):
    # 1. search pharmacies
    pharmacies = search_pharmacies(req.medicine_name)
    if not pharmacies:
        raise HTTPException(status_code=404, detail="no pharmacies found for medicine")

    # 2. choose cheapest (decision tool handles discount logic)
    insurance = {"covered": False, "discount": 0}
    best = choose_best_pharmacy(pharmacies, insurance)

    # 3. create DB order with status pending
    order = db_service.create_order(db, name=req.medicine_name, user_id=req.user_id, status="pending")

    # 4. call Pine Labs create one-time payment
    try:
        pay = pinelabs_service.create_one_time_payment(order_id=order.order_id, amount=best["price"], description=f"{req.medicine_name} from {best['pharmacy']}")
    except pinelabs_service.PineLabsError as e:
        raise HTTPException(status_code=502, detail=str(e))

    checkout_url = pay.get("payment_url") or pay.get("transaction_id")

    # 5. return response
    return AgentCreateResponse(order_id=order.order_id, pharmacy=best["pharmacy"], price=best["price"], checkout_url=checkout_url)


class AgentOrderRequest(BaseModel):
    medicine_name: str
    subscription: bool = False
    user_id: str


@router.post("/agent/order")
def agent_order(req: AgentOrderRequest, db: Session = Depends(db_service.get_db)):
    # 1. search pharmacies
    pharmacies = search_pharmacies(req.medicine_name)
    if not pharmacies:
        raise HTTPException(status_code=404, detail="no pharmacies found for medicine")

    # 2. choose best pharmacy
    insurance = {"covered": False, "discount": 0}
    best = choose_best_pharmacy(pharmacies, insurance)

    # 3. create DB order with status pending
    order = db_service.create_order(db, name=req.medicine_name, user_id=req.user_id, status="pending")

    # 4. depending on subscription flag, call Pine Labs
    try:
        if req.subscription:
            # create autopay mandate
            mand = pinelabs_service.create_autopay_mandate(user_id=req.user_id, amount=best["price"], frequency="monthly")
            approval_url = mand.get("approval_url") or mand.get("mandate_url")
            return {"status": "mandate_created", "mandate_url": approval_url, "order_id": order.order_id}
        else:
            pay = pinelabs_service.create_one_time_payment(order_id=order.order_id, amount=best["price"], description=f"{req.medicine_name} from {best['pharmacy']}")
            payment_url = pay.get("payment_url")
            return {"status": "success", "order_id": order.order_id, "payment_url": payment_url}
    except pinelabs_service.PineLabsError as e:
        raise HTTPException(status_code=502, detail=str(e))
