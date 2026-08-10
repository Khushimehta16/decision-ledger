from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.tender_schema import (
    TenderCreate,
    TenderResponse
)

router = APIRouter(
    prefix="/tenders",
    tags=["Tenders"]
)

tenders = []


@router.post(
    "/",
    response_model=TenderResponse
)
def create_tender(data: TenderCreate):

    tender = {
        "id": str(uuid4()),
        "title": data.title,
        "domain": data.domain,
        "company_id": data.company_id
    }

    tenders.append(tender)

    return tender


@router.get("/")
def get_tenders():

    return {
        "tenders": tenders
    }


@router.get("/{tender_id}")
def get_tender(tender_id: str):

    for tender in tenders:
        if tender["id"] == tender_id:
            return tender

    raise HTTPException(
        status_code=404,
        detail="Tender not found"
    )