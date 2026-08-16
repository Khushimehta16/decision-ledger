from app.services.decision_memory import (
    DecisionMemory
)


class EvaluationService:

    def __init__(self, store):

        self.memory = DecisionMemory(
            store
        )

    def evaluate(
        self,
        requirements: list[dict],
        proposal: list[dict]
    ) -> dict:

        proposal_values = {
            item["field"]: item["value"]
            for item in proposal
        }

        results = []

        green = 0
        yellow = 0
        red = 0

        for requirement in requirements:

            field = requirement["field"]

            required = requirement["value"]

            proposed = proposal_values.get(
                field
            )

            historical = (
                self.memory.find_similar(
                    field
                )
            )

            result = self._evaluate_field(
                field,
                required,
                proposed,
                historical
            )

            # Carry through page/bbox from the tender extraction so the
            # frontend doesn't need to cross-reference two separate lists.
            result["page"] = requirement.get("page")
            result["bbox"] = requirement.get("bbox")

            results.append(result)

            results.append(result)

            if result["status"] == "green":
                green += 1

            elif result["status"] == "yellow":
                yellow += 1

            else:
                red += 1

        if red > 0:

            decision = "rejected"

        elif yellow > 0:

            decision = "needs_review"

        else:

            decision = "approved"

        return {
            "evaluation": results,

            "decision": decision,

            "summary": {
                "total": len(results),
                "green": green,
                "yellow": yellow,
                "red": red
            }
        }

    def _evaluate_field(
        self,
        field,
        required,
        proposed,
        historical
    ) -> dict:

        if proposed is None:

            return {
                "field": field,
                "required": required,
                "proposed": None,
                "status": "red",
                "reason": (
                    "Proposal does not provide "
                    "this requirement."
                ),
                "historical_evidence": {
                    "found": bool(historical)
                }
            }

        if not historical:

            # Requirement is satisfied,
            # but there is no history.

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "yellow",
                "reason": (
                    "Proposal satisfies the "
                    "requirement, but no historical "
                    "decision exists."
                ),
                "historical_evidence": {
                    "found": False
                }
            }

        historical_values = [
            item["value"]
            for item in historical
            if item.get("value") is not None
        ]

        if proposed in historical_values:

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "green",
                "reason": (
                    "This value matches a "
                    "previously recorded decision."
                ),
                "historical_evidence": {
                    "found": True
                }
            }

        numeric_history = all(
            isinstance(
                value,
                (int, float)
            )
            for value in historical_values
        )

        if (
            isinstance(
                proposed,
                (int, float)
            )
            and historical_values
            and numeric_history
        ):

            minimum = min(
                historical_values
            )

            maximum = max(
                historical_values
            )

            if minimum <= proposed <= maximum:

                return {
                    "field": field,
                    "required": required,
                    "proposed": proposed,
                    "status": "green",
                    "historical_range": {
                        "min": minimum,
                        "max": maximum
                    },
                    "reason": (
                        "The proposed value is within "
                        "the historically accepted "
                        "range."
                    ),
                    "historical_evidence": {
                        "found": True
                    }
                }

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "yellow",
                "historical_range": {
                    "min": minimum,
                    "max": maximum
                },
                "reason": (
                    "The proposal is outside the "
                    "historically accepted range "
                    "and requires review."
                ),
                "historical_evidence": {
                    "found": True
                }
            }

        return {
            "field": field,
            "required": required,
            "proposed": proposed,
            "status": "yellow",
            "reason": (
                "The proposal satisfies the "
                "requirement, but this value has "
                "not previously been recorded."
            ),
            "historical_evidence": {
                "found": True
            }
        }