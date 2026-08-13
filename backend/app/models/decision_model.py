from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    DateTime,
    JSON
)

from app.core.database import Base


class Decision(Base):

    __tablename__ = "decisions"

    id = Column(
        String,
        primary_key=True,
        index=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    tender_id = Column(
        String,
        nullable=True
    )

    proposal_id = Column(
        String,
        nullable=True
    )

    company_id = Column(
        String,
        nullable=True
    )

    decision = Column(
        String,
        nullable=False
    )

    outcome = Column(
        String,
        nullable=True
    )

    reason = Column(
        String,
        nullable=True
    )

    fields = Column(
        JSON,
        nullable=True
    )

    evaluation = Column(
        JSON,
        nullable=True
    )

    summary = Column(
        JSON,
        nullable=True
    )

    recommendation = Column(
        JSON,
        nullable=True
    )