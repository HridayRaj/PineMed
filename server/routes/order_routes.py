from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from sqlalchemy.orm import Session

from services import db_service

router = APIRouter(prefix="/order", tags=["order"])


@router.post("/", response_model=dict)
def create_order(name: str, user_id: str, db: Session = Depends(db_service.get_db)):
    user = db.query(db_service.User).filter(db_service.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    o = db_service.create_order(db, name=name, user_id=user_id)
    return {"order_id": o.order_id, "status": o.status}


@router.get("/{order_id}")
def get_order(order_id: str, db: Session = Depends(db_service.get_db)):
    o = db_service.get_order_by_id(db, order_id)
    if not o:
        raise HTTPException(status_code=404, detail="order not found")
    return {
        "order_id": o.order_id,
        "name": o.name,
        "status": o.status,
        "created_at": o.created_at.isoformat(),
        "user_id": o.user_id,
    }


@router.get("/")
def get_orders(user_id: Optional[str] = Query(None), db: Session = Depends(db_service.get_db)):
    if not user_id:
        raise HTTPException(status_code=400, detail="user_id required")
    orders = db_service.get_orders_by_user(db, user_id)
    return [
        {"order_id": o.order_id, "name": o.name, "status": o.status, "created_at": o.created_at.isoformat()}
        for o in orders
    ]


@router.get("/delete")
def delete_order(id: str, user_id: Optional[str] = None, db: Session = Depends(db_service.get_db)):
    o = db_service.soft_delete_order(db, id, user_id)
    if not o:
        raise HTTPException(status_code=404, detail="order not found or not authorized")
    return {"order_id": o.order_id, "status": o.status}
