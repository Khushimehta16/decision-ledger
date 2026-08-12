from typing import Any

from fastapi import APIRouter

from app.services.requirement_matcher import RequirementMatcher


router = APIRouter(
    prefix="/matching",
    tags=["Requirement Matching"]
)


@router.post("/")
def compare_requirement(
    requirement: dict[str, Any],
    proposal: dict[str, Any]
):
    result = RequirementMatcher.compare(
        requirement=requirement,
        proposal=proposal
    )

    return {
        "result": result
    }