from fastapi import APIRouter

from app.services.decision_classifier import DecisionClassifier


router = APIRouter(
    prefix="/classification",
    tags=["Decision Classification"]
)


@router.post("/")
def classify_decision(evaluation: dict):

    result = DecisionClassifier.classify(
        evaluation
    )

    return result