from app.services.decision_memory import DecisionMemory
class EvaluationService:

    def __init__(self, store):
        self.memory = DecisionMemory(store)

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

            proposed = proposal_values.get(field)

            historical = self.memory.find_similar(field)

            result = self._evaluate_field(
                field,
                required,
                proposed,
                historical
            )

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

        # -------------------------
        # Missing proposal value
        # -------------------------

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

        # -------------------------
        # Check tender requirement
        # -------------------------

        requirement_met = self._meets_requirement(
            required,
            proposed,
            field
        )

        if not requirement_met:

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "red",
                "reason": (
                    "Proposal does not meet "
                    "the required value."
                ),
                "historical_evidence": {
                    "found": bool(historical)
                }
            }

        # -------------------------
        # No historical evidence
        # -------------------------

        if not historical:

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "yellow",
                "reason": (
                    "Proposal satisfies the requirement, "
                    "but no historical decision exists."
                ),
                "historical_evidence": {
                    "found": False
                }
            }

        # -------------------------
        # Separate wins and losses
        # -------------------------

        winning_values = []
        losing_values = []

        for item in historical:

            value = item.get("value")
            outcome = item.get("outcome")

            if outcome == "won":
                winning_values.append(value)

            elif outcome == "lost":
                losing_values.append(value)

        # -------------------------
        # Exact historical WIN
        # -------------------------

        if proposed in winning_values:

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "green",
                "reason": (
                    "This value matches a value "
                    "from a previously won bid."
                ),
                "historical_evidence": {
                    "found": True,
                    "winning_values": winning_values,
                    "losing_values": losing_values
                }
            }

        # -------------------------
        # Exact historical LOSS
        # -------------------------

        if proposed in losing_values:

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "yellow",
                "reason": (
                    "This value has appeared in a "
                    "previously lost bid and requires review."
                ),
                "historical_evidence": {
                    "found": True,
                    "winning_values": winning_values,
                    "losing_values": losing_values
                }
            }

        # -------------------------
        # Numeric historical evidence
        # -------------------------

        numeric_wins = [
            value
            for value in winning_values
            if isinstance(value, (int, float))
        ]

        numeric_losses = [
            value
            for value in losing_values
            if isinstance(value, (int, float))
        ]

        if (
            isinstance(proposed, (int, float))
            and numeric_wins
        ):

            minimum = min(numeric_wins)
            maximum = max(numeric_wins)

            if minimum <= proposed <= maximum:

                return {
                    "field": field,
                    "required": required,
                    "proposed": proposed,
                    "status": "green",
                    "historical_evidence": {
                        "found": True,
                        "winning_range": {
                            "min": minimum,
                            "max": maximum
                        },
                        "losing_values": numeric_losses
                    },
                    "reason": (
                        "The proposed value falls within "
                        "the range of previously won bids."
                    )
                }

            return {
                "field": field,
                "required": required,
                "proposed": proposed,
                "status": "yellow",
                "historical_evidence": {
                    "found": True,
                    "winning_range": {
                        "min": minimum,
                        "max": maximum
                    },
                    "losing_values": numeric_losses
                },
                "reason": (
                    "The proposal satisfies the tender requirement "
                    "but falls outside the historically successful range."
                )
            }

        # -------------------------
        # Unseen value
        # -------------------------

        return {
            "field": field,
            "required": required,
            "proposed": proposed,
            "status": "yellow",
            "reason": (
                "The proposal satisfies the requirement, "
                "but this value has not been historically validated."
            ),
            "historical_evidence": {
                "found": True,
                "winning_values": winning_values,
                "losing_values": losing_values
            }
        }

    @staticmethod
    def _meets_requirement(
        required,
        proposed,
        field
    ) -> bool:

        # Numeric requirements such as experience
        if isinstance(required, (int, float)):

            if not isinstance(proposed, (int, float)):
                return False

            # Experience: higher is better
            if field == "experience":
                return proposed >= required

            # Delivery: lower is better
            if field == "delivery_period":
                return proposed <= required

            return proposed >= required

        # String requirement
        return proposed == required