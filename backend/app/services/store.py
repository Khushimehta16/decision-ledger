from datetime import datetime
from uuid import uuid4


class DecisionStore:

    def __init__(self):
        self.records = []

    def save(self, record: dict) -> dict:

        ledger_record = {
            "id": str(uuid4()),
            "created_at": datetime.utcnow().isoformat(),
            **record
        }

        self.records.append(ledger_record)

        return ledger_record

    def get_all(self) -> list[dict]:
        return self.records

    def get_by_id(self, record_id: str) -> dict | None:

        for record in self.records:

            if record["id"] == record_id:
                return record

        return None

    def find_by_decision(
        self,
        decision: str
    ) -> list[dict]:

        return [
            record
            for record in self.records
            if record.get("decision") == decision
        ]


decision_store = DecisionStore()