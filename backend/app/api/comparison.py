from fastapi import APIRouter
from pydantic import BaseModel

from app.services.comparison_service import ComparisonService


router = APIRouter(
    prefix="/compare",
    tags=["Comparison"]
)


class ComparisonRequest(BaseModel):
    requirements: list[dict]
    proposal: list[dict]


@router.post("/")
def compare_documents(data: ComparisonRequest):

    result = ComparisonService.compare(
        data.requirements,
        data.proposal
    )

    return {
        "comparisons": result
    }