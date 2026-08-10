from pydantic import BaseModel


class TenderCreate(BaseModel):
    title: str
    domain: str
    company_id: str


class TenderResponse(BaseModel):
    id: str
    title: str
    domain: str
    company_id: str