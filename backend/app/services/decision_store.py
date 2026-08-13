from uuid import uuid4
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.decision_model import Decision


class DecisionStore:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # SAVE
    # -------------------------------------------------

    def save(
        self,
        record: dict
    ) -> dict:

        decision = Decision(
            id=record.get(
                "id",
                str(uuid4())
            ),

            created_at=record.get(
                "created_at",
                datetime.utcnow()
            ),

            tender_id=record.get(
                "tender_id"
            ),

            proposal_id=record.get(
                "proposal_id"
            ),

            company_id=record.get(
                "company_id"
            ),

            decision=record.get(
                "decision"
            ),

            outcome=record.get(
                "outcome"
            ),

            reason=record.get(
                "reason"
            ),

            fields=record.get(
                "fields",
                []
            ),

            evaluation=record.get(
                "evaluation",
                []
            ),

            summary=record.get(
                "summary",
                {}
            ),

            recommendation=record.get(
                "recommendation",
                {}
            )
        )

        self.db.add(decision)

        self.db.commit()

        self.db.refresh(decision)

        return self._to_dict(
            decision
        )

    # -------------------------------------------------
    # GET ALL
    # -------------------------------------------------

    def get_all(self) -> list[dict]:

        records = (
            self.db
            .query(Decision)
            .order_by(
                Decision.created_at.desc()
            )
            .all()
        )

        return [
            self._to_dict(record)
            for record in records
        ]

    # -------------------------------------------------
    # GET BY ID
    # -------------------------------------------------

    def get_by_id(
        self,
        record_id: str
    ) -> dict | None:

        record = (
            self.db
            .query(Decision)
            .filter(
                Decision.id == record_id
            )
            .first()
        )

        if not record:
            return None

        return self._to_dict(
            record
        )

    # -------------------------------------------------
    # FIND BY DECISION
    # -------------------------------------------------

    def find_by_decision(
        self,
        decision: str
    ) -> list[dict]:

        records = (
            self.db
            .query(Decision)
            .filter(
                Decision.decision == decision
            )
            .order_by(
                Decision.created_at.desc()
            )
            .all()
        )

        return [
            self._to_dict(record)
            for record in records
        ]

    # -------------------------------------------------
    # CONVERT SQLAlchemy MODEL -> DICT
    # -------------------------------------------------

    @staticmethod
    def _to_dict(
        record: Decision
    ) -> dict:

        return {
            "id": record.id,

            "created_at": (
                record.created_at.isoformat()
                if record.created_at
                else None
            ),

            "tender_id": record.tender_id,

            "proposal_id": record.proposal_id,

            "company_id": record.company_id,

            "decision": record.decision,

            "outcome": record.outcome,

            "reason": record.reason,

            "fields": record.fields or [],

            "evaluation": (
                record.evaluation or []
            ),

            "summary": (
                record.summary or {}
            ),

            "recommendation": (
                record.recommendation or {}
            )
        }