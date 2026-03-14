from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from sqlalchemy.orm import Session
from pydantic import BaseModel

from services import db_service, pinelabs_service
from tools.pharmacy_tool import search_pharmacies
from tools.decision_tool import choose_best_pharmacy

router = APIRouter(prefix="/subscription", tags=["subscription"])


class CreateSubRequest(BaseModel):
    user_id: str
    medicine_name: str
    frequency_days: int


@router.post("/create")
def create_subscription_with_mandate(payload: CreateSubRequest, db: Session = Depends(db_service.get_db)):
    # 1. pick price from mock pharmacies
    pharmacies = search_pharmacies(payload.medicine_name)
    if not pharmacies:
        raise HTTPException(status_code=404, detail="no pharmacies found for medicine")
    best = choose_best_pharmacy(pharmacies, {"covered": False, "discount": 0})
    amount = best.get("price")

    # 2. create subscription record (pending)
    sub = db_service.create_subscription(db, name=payload.medicine_name, user_id=payload.user_id, order_id=None, next_schedule_date=None, amount=amount, frequency_days=payload.frequency_days, status=False)

    # 3. call PineLabs to create autopay mandate
    try:
        resp = pinelabs_service.create_autopay_mandate(user_id=payload.user_id, amount=amount, frequency=str(payload.frequency_days))
    except pinelabs_service.PineLabsError as e:
        raise HTTPException(status_code=502, detail=str(e))

    mandate_id = resp.get("mandate_id")
    approval_url = resp.get("approval_url") or resp.get("raw", {}).get("approval_url") if isinstance(resp.get("raw"), dict) else None

    # 4. save mandate info (status remains False until user approves)
    db_service.set_subscription_mandate(db, sub.subscription_id, mandate_id=mandate_id, approval_url=approval_url, status=False)

    return {"subscription_id": sub.subscription_id, "mandate_id": mandate_id, "approval_url": approval_url}


@router.post("/", response_model=dict)
def create_subscription(name: str, user_id: str, order_id: str, next_schedule_date: Optional[str] = None, db: Session = Depends(db_service.get_db)):
    user = db.query(db_service.User).filter(db_service.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    s = db_service.create_subscription(db, name=name, user_id=user_id, order_id=order_id, next_schedule_date=next_schedule_date)
    return {"subscription_id": s.subscription_id, "status": s.status}


@router.get("/{subscription_id}")
def get_subscription(subscription_id: str, db: Session = Depends(db_service.get_db)):
    s = db_service.get_subscription_by_id(db, subscription_id)
    if not s:
        raise HTTPException(status_code=404, detail="subscription not found")
    return {
        "subscription_id": s.subscription_id,
        "name": s.name,
        "status": s.status,
        "next_schedule_date": s.next_schedule_date,
        "user_id": s.user_id,
        "order_id": s.order_id,
        "mandate_id": s.mandate_id,
        "approval_url": s.approval_url,
    }


@router.get("/list")
def get_subscriptions(user_id: str = Query(...), status: Optional[int] = Query(1), db: Session = Depends(db_service.get_db)):
    st = bool(int(status))
    subs = db_service.get_subscriptions_by_user_status(db, user_id, st)
    return [
        {"subscription_id": s.subscription_id, "name": s.name, "status": s.status, "next_schedule_date": s.next_schedule_date}
        for s in subs
    ]


@router.get("/delete")
def delete_subscription(id: Optional[str] = None, order_id: Optional[str] = None, user_id: Optional[str] = None, db: Session = Depends(db_service.get_db)):
    s = db_service.soft_delete_subscription(db, subscription_id=id, order_id=order_id, user_id=user_id)
    if not s:
        raise HTTPException(status_code=404, detail="subscription not found or not authorized")
    return {"subscription_id": s.subscription_id, "status": s.status}
