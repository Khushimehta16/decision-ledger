from uuid import uuid4

from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.schemas.decision_schema import (
    DecisionCreate,
    DecisionResponse
)

from app.core.database import get_db

from app.services.decision_store import (
    DecisionStore
)


router = APIRouter(
    prefix="/decisions",
    tags=["Decision History"]
)


# =====================================================
# CREATE DECISION
# =====================================================

@router.post(
    "/",
    response_model=DecisionResponse
)
def create_decision(
    data: DecisionCreate,
    db: Session = Depends(get_db)
):

    store = DecisionStore(db)

    decision = {
        "id": str(uuid4()),

        "tender_id": data.tender_id,

        "proposal_id": data.proposal_id,

        "company_id": data.company_id,

        "decision": data.decision,

        "outcome": data.outcome,

        "reason": data.reason,

        "fields": [
            item.model_dump()
            for item in data.fields
        ]
    }

    return store.save(
        decision
    )


# =====================================================
# GET ALL DECISIONS
# =====================================================

@router.get("/")
def get_decisions(
    db: Session = Depends(get_db)
):

    store = DecisionStore(db)

    records = store.get_all()

    return {
        "count": len(records),
        "decisions": records
    }


# =====================================================
# GET DECISION BY ID
# =====================================================

@router.get("/{decision_id}")
def get_decision(
    decision_id: str,
    db: Session = Depends(get_db)
):

    store = DecisionStore(db)

    decision = store.get_by_id(
        decision_id
    )

    if not decision:

        raise HTTPException(
            status_code=404,
            detail="Decision not found"
        )

    return decision