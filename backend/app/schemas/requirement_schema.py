from typing import Any

from pydantic import BaseModel


class RequirementCreate(BaseModel):
    tender_id: str
    field_name: str
    quantifiable_value: dict[str, Any]


class RequirementResponse(BaseModel):
    id: str
    tender_id: str
    field_name: str
    quantifiable_value: dict[str, Any]