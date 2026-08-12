from datetime import datetime


class DecisionStore:

    def __init__(self):
        self.decisions = []

    def save(self, decision: dict) -> dict:
        record = {
            "id": len(self.decisions) + 1,
            "created_at": datetime.utcnow().isoformat(),
            **decision
        }

        self.decisions.append(record)

        return record

    def get_all(self) -> list[dict]:
        return self.decisions

    def get_by_id(self, decision_id: int):
        for decision in self.decisions:
            if decision["id"] == decision_id:
                return decision

        return None