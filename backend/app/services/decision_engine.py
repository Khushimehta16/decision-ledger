class DecisionEngine:

    @staticmethod
    def evaluate(
        required: dict,
        proposed: dict
    ) -> dict:

        result = {}

        for field, required_value in required.items():

            proposed_value = proposed.get(field)

            if proposed_value is None:
                result[field] = {
                    "status": "red",
                    "reason": "Value not provided"
                }
                continue

            if proposed_value == required_value:
                result[field] = {
                    "status": "green",
                    "reason": "Requirement fully satisfied"
                }

            else:
                result[field] = {
                    "status": "yellow",
                    "reason": "Requirement partially differs"
                }

        return result