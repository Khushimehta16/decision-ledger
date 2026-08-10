from fastapi import APIRouter

from app.schemas.decision_schema import (
    DecisionMemoryCreate,
    DecisionMemoryResponse
)

from app.services.decision_memory import DecisionMemory
from app.services.recommendation_service import RecommendationService
from app.services.decision_analyzer import DecisionAnalyzer


router = APIRouter(
    prefix="/decisions",
    tags=["Decisions"]
)


memory_service = DecisionMemory()
recommendation_service = RecommendationService()


@router.post(
    "/memory",
    response_model=DecisionMemoryResponse
)
def create_decision_memory(
    data: DecisionMemoryCreate
):

    memory = memory_service.create_memory(
        requirement=data.requirement,
        decision=data.decision,
        reason=data.reason,
        context=data.context
    )

    return memory


@router.get("/memory")
def get_decision_memories():

    return {
        "message": "Decision memories are stored in Qdrant."
    }


@router.post("/memory/search")
def search_decision_memory(
    requirement: str
):

    matches = memory_service.find_similar(
        requirement
    )

    return {
        "requirement": requirement,
        "matches": matches
    }


@router.post("/recommend")
def get_recommendation(
    requirement: str
):

    matches = memory_service.find_similar(
        requirement
    )

    recommendation = recommendation_service.generate_recommendation(
        requirement=requirement,
        memories=matches
    )

    return {
        "requirement": requirement,
        **recommendation
    }


@router.post("/analyze")
def analyze_decision(
    requirement: str
):

    matches = memory_service.find_similar(
        requirement
    )

    recommendation = recommendation_service.generate_recommendation(
        requirement=requirement,
        memories=matches
    )

    analysis = DecisionAnalyzer.analyze(
        recommendation
    )

    return {
        "requirement": requirement,
        **analysis
    }