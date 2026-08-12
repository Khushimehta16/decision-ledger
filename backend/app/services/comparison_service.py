class ComparisonService:

    @staticmethod
    def compare(
        requirements: list[dict],
        proposal: list[dict]
    ) -> list[dict]:

        proposal_values = {
            item["field"]: item["value"]
            for item in proposal
        }

        comparisons = []

        for requirement in requirements:

            field = requirement["field"]
            required = requirement["value"]
            proposed = proposal_values.get(field)

            comparisons.append({
                "field": field,
                "required": required,
                "proposed": proposed
            })

        return comparisons