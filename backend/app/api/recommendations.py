from fastapi import APIRouter

router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"]
)


@router.post("/")
def get_recommendation(evaluation: dict):

    statuses = [
        item.get("status")
        for item in evaluation.values()
        if isinstance(item, dict)
    ]

    if "red" in statuses:
        recommendation = "Reject"

    elif "yellow" in statuses:
        recommendation = "Review"

    else:
        recommendation = "Accept"

    return {
        "recommendation": recommendation
    }