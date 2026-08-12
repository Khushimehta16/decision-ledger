from pydantic import BaseModel


class CompanyCreate(BaseModel):
    name: str
    domain: str


class CompanyResponse(BaseModel):
    id: str
    name: str
    domain: str