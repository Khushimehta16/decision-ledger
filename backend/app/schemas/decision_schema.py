from typing import Literal

from pydantic import BaseModel


class DecisionCreate(BaseModel):
    proposal_id: str
    status: Literal[
        "accepted",
        "rejected",
        "neither"
    ]


class DecisionResponse(BaseModel):
    id: str
    proposal_id: str
    status: str