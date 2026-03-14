from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from sqlalchemy.orm import Session

from agent.commerce_agent import process_chat
from models.order_model import ChatRequest, ChatResponse
from services import db_service
from routes.user_routes import router as user_router
from routes.order_routes import router as order_router
from routes.subscription_routes import router as subscription_router
from routes.agent_routes import router as agent_router
from routes.orchestrator_routes import router as orchestrator_router
from tasks.scheduler import start_scheduler, stop_scheduler

app = FastAPI(title="Autonomous Medicine Purchase Agent")


@app.on_event("startup")
def startup():
    db_service.init_db()
    # start background scheduler for subscription agent
    try:
        start_scheduler()
    except Exception:
        pass


@app.on_event("shutdown")
def shutdown_event():
    try:
        stop_scheduler()
    except Exception:
        pass


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(db_service.get_db)):
    result = process_chat(req.user_message, recurring=req.recurring, recurring_date=req.recurring_date)
    # persist order into DB for demo (uses user id placeholder)
    if result.get("order"):
        order = result["order"]
        db_service.create_order(db, name=order.get("medicine"), user_id=order.get("id"), status=order.get("status"))
    return ChatResponse(**result)


# include modular routers
app.include_router(user_router)
app.include_router(order_router)
app.include_router(subscription_router)
app.include_router(agent_router)
app.include_router(orchestrator_router)

# Enable CORS for local React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
