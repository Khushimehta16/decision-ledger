from fastapi import APIRouter

from app.services.decision_engine import DecisionEngine


router = APIRouter(
    prefix="/evaluate",
    tags=["Decision Evaluation"]
)


@router.post("/")
def evaluate_decision(
    required: dict,
    proposed: dict
):
    result = DecisionEngine.evaluate(
        required=required,
        proposed=proposed
    )

    return {
        "evaluation": result
    }