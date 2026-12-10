from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from app.core.database import get_db
from app.agents.lead_agent import run_lead_agent


router = APIRouter(prefix="/agent", tags=["AI Agent"])


class AgentRequest(BaseModel):
    message: str = Field(min_length=5, max_length=5000)


@router.post("/chat")
def agent_chat(
    request: AgentRequest,
    db: Session = Depends(get_db)
):
    try:
        result = run_lead_agent(request.message, db)

        return {
            "status": "success",
            "response": result
        }

    except Exception as e:
        print("AGENT ERROR:", repr(e))
        raise HTTPException(
            status_code=502,
            detail="Agent execution failed"
        )