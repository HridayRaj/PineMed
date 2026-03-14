from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from models.user_model import RegisterRequest, LoginRequest, TokenResponse
from services import db_service

router = APIRouter(prefix="/user", tags=["user"])


@router.post("/register", response_model=TokenResponse)
def register(payload: RegisterRequest, db: Session = Depends(db_service.get_db)):
    existing = db_service.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="email already registered")
    user = db_service.create_user(db, name=payload.name, email=payload.email, password=payload.password)
    if not user.token:
        user.token = f"token_{user.id}"
        db.add(user)
        db.commit()
        db.refresh(user)
    return TokenResponse(token=user.token)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(db_service.get_db)):
    user = db_service.authenticate_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")
    return TokenResponse(token=user.token)
