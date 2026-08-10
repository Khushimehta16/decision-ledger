from typing import Any

from pydantic import BaseModel


class ProposalCreate(BaseModel):
    applied_tender_id: str
    field_name: str
    proposed: dict[str, Any]


class ProposalResponse(BaseModel):
    id: str
    applied_tender_id: str
    field_name: str
    proposed: dict[str, Any]