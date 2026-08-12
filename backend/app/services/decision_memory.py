class DecisionMemory:

    def __init__(self, store):
        self.store = store

    def find_similar(self, field: str) -> list[dict]:
        """
        Find historical decisions that contain
        the requested field.
        """

        decisions = self.store.get_all()

        matches = []

        for decision in decisions:

            fields = decision.get("fields", [])

            for item in fields:

                if item.get("field") != field:
                    continue

                matches.append({
                    "field": field,
                    "value": item.get("value"),
                    "decision": decision.get("decision"),
                    "outcome": decision.get("outcome"),
                    "reason": decision.get("reason"),
                    "tender_id": decision.get("tender_id"),
                    "proposal_id": decision.get("proposal_id"),
                    "company_id": decision.get("company_id")
                })

        return matches