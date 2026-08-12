from pydantic import BaseModel
from typing import Any


class ProposalCreate(BaseModel):
    applied_tender_id: str
    field_name: str
    proposed: Any


class ProposalResponse(BaseModel):
    id: str
    applied_tender_id: str
    field_name: str
    proposed: Any


class ProposalField(BaseModel):
    field: str
    value: Any
    unit: str | None = None
    source_text: str | None = None


class ProposalData(BaseModel):
    fields: list[ProposalField]