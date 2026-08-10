from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.proposal_schema import (
    ProposalCreate,
    ProposalResponse
)

router = APIRouter(
    prefix="/proposals",
    tags=["Proposals"]
)

proposals = []


@router.post(
    "/",
    response_model=ProposalResponse
)
def create_proposal(data: ProposalCreate):

    proposal = {
        "id": str(uuid4()),
        "applied_tender_id": data.applied_tender_id,
        "field_name": data.field_name,
        "proposed": data.proposed
    }

    proposals.append(proposal)

    return proposal


@router.get("/")
def get_proposals():

    return {
        "proposals": proposals
    }


@router.get("/{proposal_id}")
def get_proposal(proposal_id: str):

    for proposal in proposals:
        if proposal["id"] == proposal_id:
            return proposal

    raise HTTPException(
        status_code=404,
        detail="Proposal not found"
    )