from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.decision_service import DecisionService


router = APIRouter(
    prefix="/decision-results",
    tags=["Decision Results"]
)


class DecisionResultRequest(BaseModel):
    requirement: dict[str, Any]
    proposal: dict[str, Any]
    evaluation: dict[str, Any]
    decision: str
    recommendation: dict[str, Any]


@router.post("/")
def create_decision_result(
    data: DecisionResultRequest
):

    return DecisionService.create_decision(
        requirement=data.requirement,
        proposal=data.proposal,
        evaluation=data.evaluation,
        decision=data.decision,
        recommendation=data.recommendation
    )