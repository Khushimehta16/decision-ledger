from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.decision_schema import (
    DecisionCreate,
    DecisionResponse
)

router = APIRouter(
    prefix="/decisions",
    tags=["Decisions"]
)

decisions = []


@router.post(
    "/",
    response_model=DecisionResponse
)
def create_decision(data: DecisionCreate):

    decision = {
        "id": str(uuid4()),
        "proposal_id": data.proposal_id,
        "status": data.status
    }

    decisions.append(decision)

    return decision


@router.get("/")
def get_decisions():

    return {
        "decisions": decisions
    }


@router.get("/{decision_id}")
def get_decision(decision_id: str):

    for decision in decisions:
        if decision["id"] == decision_id:
            return decision

    raise HTTPException(
        status_code=404,
        detail="Decision not found"
    )