from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import uuid
from passlib.hash import bcrypt
from models.db_models import Base, User, Order, Subscription

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# ORM models are defined in models/db_models.py and imported above


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# User functions
def create_user(db, name: str, email: str, password: str):
    hashed = bcrypt.hash(password)
    user = User(name=name, email=email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db, email: str):
    return db.query(User).filter(User.email == email).first()


def authenticate_user(db, email: str, password: str):
    u = get_user_by_email(db, email)
    if not u:
        return None
    if bcrypt.verify(password, u.hashed_password):
        # naive token
        if not u.token:
            u.token = f"token_{uuid.uuid4()}"
            db.add(u)
            db.commit()
            db.refresh(u)
        return u
    return None


# Order functions
def create_order(db, name: str, user_id: str, status: str = "pending", subscription_id: str = None, pharmacy: str = None, price: int = None):
    o = Order(name=name, user_id=user_id, status=status, subscription_id=subscription_id, pharmacy=pharmacy, price=price)
    db.add(o)
    db.commit()
    db.refresh(o)
    return o


def get_order_by_id(db, order_id: str):
    return db.query(Order).filter(Order.order_id == order_id).first()


def get_orders_by_user(db, user_id: str):
    return db.query(Order).filter(Order.user_id == user_id).all()


def get_all_active_subscriptions(db):
    return db.query(Subscription).filter(Subscription.status == True).all()


def get_due_subscriptions(db, upto_date):
    """Return active subscriptions whose next_schedule_date is <= upto_date.

    `upto_date` should be a date object. Subscription.next_schedule_date stored as ISO date string.
    """
    from datetime import datetime

    results = []
    subs = get_all_active_subscriptions(db)
    for s in subs:
        if not s.next_schedule_date:
            continue
        try:
            nd = datetime.fromisoformat(s.next_schedule_date).date()
        except Exception:
            continue
        if nd <= upto_date:
            results.append(s)
    return results


def soft_delete_order(db, order_id: str, user_id: str = None):
    o = get_order_by_id(db, order_id)
    if not o:
        return None
    if user_id and o.user_id != user_id:
        return None
    o.status = "cancelled"
    db.add(o)
    db.commit()
    db.refresh(o)
    # also deactivate subscription if present
    if o.subscription_id:
        soft_delete_subscription(db, subscription_id=o.subscription_id)
    return o


# Subscription functions
def create_subscription(db, name: str, user_id: str, order_id: str, next_schedule_date: str = None, amount: int = None, frequency_days: int = None, mandate_id: str = None, approval_url: str = None, status: bool = False):
    s = Subscription(
        name=name,
        user_id=user_id,
        order_id=order_id,
        next_schedule_date=next_schedule_date,
        amount=amount,
        frequency_days=frequency_days,
        mandate_id=mandate_id,
        approval_url=approval_url,
        status=status,
    )
    db.add(s)
    db.commit()
    db.refresh(s)
    # attach subscription to order
    o = get_order_by_id(db, order_id)
    if o:
        o.subscription_id = s.subscription_id
        db.add(o)
        db.commit()
        db.refresh(o)
    return s


def get_subscription_by_id(db, subscription_id: str):
    return db.query(Subscription).filter(Subscription.subscription_id == subscription_id).first()


def get_subscriptions_by_user_status(db, user_id: str, status: bool):
    return db.query(Subscription).filter(Subscription.user_id == user_id, Subscription.status == status).all()


def soft_delete_subscription(db, subscription_id: str = None, order_id: str = None, user_id: str = None):
    if subscription_id:
        s = get_subscription_by_id(db, subscription_id)
    elif order_id and user_id:
        s = db.query(Subscription).filter(Subscription.order_id == order_id, Subscription.user_id == user_id).first()
    else:
        return None

    if not s:
        return None
    s.status = False
    db.add(s)
    db.commit()
    db.refresh(s)
    return s


def set_subscription_mandate(db, subscription_id: str, mandate_id: str = None, approval_url: str = None, status: bool = True):
    s = get_subscription_by_id(db, subscription_id)
    if not s:
        return None
    if mandate_id:
        s.mandate_id = mandate_id
    if approval_url:
        s.approval_url = approval_url
    s.status = status
    db.add(s)
    db.commit()
    db.refresh(s)
    return s
