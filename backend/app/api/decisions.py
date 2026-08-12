from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.decision_schema import (
    DecisionCreate,
    DecisionResponse
)

from app.services.store import decision_store


router = APIRouter(
    prefix="/decisions",
    tags=["Decision History"]
)


@router.post(
    "/",
    response_model=DecisionResponse
)
def create_decision(data: DecisionCreate):

    decision = {
        "id": str(uuid4()),
        "tender_id": data.tender_id,
        "proposal_id": data.proposal_id,
        "company_id": data.company_id,
        "decision": data.decision,
        "outcome": data.outcome,
        "reason": data.reason,

        "fields": [
            {
                "field": item.field,
                "value": item.value
            }
            for item in data.fields
        ]
    }

    decision_store.save(decision)

    return decision


@router.get("/")
def get_decisions():

    records = decision_store.get_all()

    return {
        "count": len(records),
        "decisions": records
    }


@router.get("/{decision_id}")
def get_decision(decision_id: str):

    decision = decision_store.get_by_id(
        decision_id
    )

    if not decision:
        raise HTTPException(
            status_code=404,
            detail="Decision not found"
        )

    return decision