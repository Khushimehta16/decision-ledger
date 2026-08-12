from uuid import uuid4

from fastapi import APIRouter, HTTPException

from backend.app.schemas.requirement import (
    RequirementCreate,
    RequirementResponse
)

router = APIRouter(
    prefix="/requirements",
    tags=["Requirements"]
)

requirements = []


@router.post(
    "/",
    response_model=RequirementResponse
)
def create_requirement(data: RequirementCreate):

    requirement = {
        "id": str(uuid4()),
        "tender_id": data.tender_id,
        "field_name": data.field_name,
        "quantifiable_value": data.quantifiable_value
    }

    requirements.append(requirement)

    return requirement


@router.get("/")
def get_requirements():

    return {
        "requirements": requirements
    }


@router.get("/{requirement_id}")
def get_requirement(requirement_id: str):

    for requirement in requirements:
        if requirement["id"] == requirement_id:
            return requirement

    raise HTTPException(
        status_code=404,
        detail="Requirement not found"
    )