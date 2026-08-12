from typing import Literal

from pydantic import BaseModel


class HistoricalField(BaseModel):
    field: str
    value: int | float | str


class DecisionCreate(BaseModel):

    tender_id: str | None = None
    proposal_id: str | None = None
    company_id: str | None = None

    decision: Literal[
        "approved",
        "rejected",
        "needs_review"
    ]

    outcome: Literal[
        "won",
        "lost",
        "pending"
    ] = "pending"

    reason: str

    fields: list[HistoricalField] = []


class DecisionResponse(BaseModel):

    id: str

    tender_id: str | None = None
    proposal_id: str | None = None
    company_id: str | None = None

    decision: str
    outcome: str
    reason: str

    fields: list[HistoricalField] = []