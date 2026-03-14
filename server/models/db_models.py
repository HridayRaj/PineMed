from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    token = Column(String, nullable=True)


class Order(Base):
    __tablename__ = "orders"
    order_id = Column(String, primary_key=True, default=lambda: f"ord_{uuid.uuid4()}")
    name = Column(String)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(String, ForeignKey("users.id"))
    pharmacy = Column(String, nullable=True)
    price = Column(Integer, nullable=True)
    subscription_id = Column(String, ForeignKey("subscriptions.subscription_id"), nullable=True)
    user = relationship("User")


class Subscription(Base):
    __tablename__ = "subscriptions"
    subscription_id = Column(String, primary_key=True, default=lambda: f"sub_{uuid.uuid4()}")
    name = Column(String)
    status = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    next_schedule_date = Column(String, nullable=True)
    amount = Column(Integer, nullable=True)
    frequency_days = Column(Integer, nullable=True)
    mandate_id = Column(String, nullable=True)
    approval_url = Column(String, nullable=True)
    user_id = Column(String, ForeignKey("users.id"))
    order_id = Column(String, ForeignKey("orders.order_id"))
    user = relationship("User")
    order = relationship("Order")
