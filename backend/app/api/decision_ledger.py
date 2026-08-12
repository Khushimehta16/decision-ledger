from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.decision_store import DecisionStore
from app.services.store import decision_store


router = APIRouter(
    prefix="/decision-ledger",
    tags=["Decision Ledger"]
)

store = DecisionStore


class DecisionCreate(BaseModel):
    tender_id: str | None = None
    proposal_id: str | None = None
    decision: str
    evaluation: dict
    summary: dict
    reason: str | None = None


@router.post("/")
def create_decision(data: DecisionCreate):

    decision = store.save(
        data.model_dump()
    )

    return {
        "message": "Decision recorded successfully",
        "decision": decision
    }


@router.get("/")
def get_decisions():

    return {
        "decisions": store.get_all()
    }


@router.get("/{decision_id}")
def get_decision(decision_id: int):

    decision = store.get_by_id(decision_id)

    if decision is None:
        raise HTTPException(
            status_code=404,
            detail="Decision not found"
        )

    return decision