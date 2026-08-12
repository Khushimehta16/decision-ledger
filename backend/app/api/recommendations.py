from fastapi import APIRouter
from pydantic import BaseModel

from app.services.store import decision_store
from app.services.recommendation_service import RecommendationService


router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"]
)


class RecommendationRequest(BaseModel):
    evaluation: dict


recommendation_service = RecommendationService(
    decision_store
)


@router.post("/")
def generate_recommendation(
    data: RecommendationRequest
):

    return recommendation_service.generate_recommendation(
        data.evaluation
    )