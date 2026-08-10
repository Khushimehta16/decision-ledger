from typing import Optional

from pydantic import BaseModel


class DecisionMemoryCreate(BaseModel):

    requirement: str

    decision: str

    reason: str

    context: Optional[str] = None


class DecisionMemoryResponse(BaseModel):

    requirement: str

    decision: str

    reason: str

    context: Optional[str] = None