"""FastAPI routes exposing the orchestrator agent endpoints."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from agent.orchestrator_agent import get_orchestrator_agent

router = APIRouter(prefix="/agent", tags=["agent"])


class OrderRequest(BaseModel):
    medicine_name: str
    subscription: bool = False
    user_id: str | None = None


@router.post("/order")
def create_order(req: OrderRequest):
    try:
        agent = get_orchestrator_agent(verbose=True)
        prompt = f"{req.json()}"
        result = agent.run(prompt)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
