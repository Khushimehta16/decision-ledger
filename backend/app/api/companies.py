from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.company_schema import (
    CompanyCreate,
    CompanyResponse
)

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

companies = []


@router.post(
    "/",
    response_model=CompanyResponse
)
def create_company(data: CompanyCreate):

    company = {
        "id": str(uuid4()),
        "name": data.name
    }

    companies.append(company)

    return company


@router.get("/")
def get_companies():

    return {
        "companies": companies
    }


@router.get("/{company_id}")
def get_company(company_id: str):

    for company in companies:
        if company["id"] == company_id:
            return company

    raise HTTPException(
        status_code=404,
        detail="Company not found"
    )