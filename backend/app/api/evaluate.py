from fastapi import APIRouter
from pydantic import BaseModel

from app.services.store import decision_store
from app.services.evaluation_service import EvaluationService


router = APIRouter(
    prefix="/evaluate",
    tags=["Evaluation"]
)


class EvaluationRequest(BaseModel):
    comparisons: list[dict]


evaluation_service = EvaluationService(
    decision_store
)


@router.post("/")
def evaluate_proposal(data: EvaluationRequest):

    requirements = [
        {
            "field": item["field"],
            "value": item["required"]
        }
        for item in data.comparisons
    ]

    proposal = [
        {
            "field": item["field"],
            "value": item["proposed"]
        }
        for item in data.comparisons
    ]

    result = evaluation_service.evaluate(
        requirements,
        proposal
    )

    return result