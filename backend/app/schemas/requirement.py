from pydantic import BaseModel
from typing import Any


class Requirement(BaseModel):
    field: str
    value: Any
    unit: str | None = None
    category: str | None = None
    source_text: str | None = None