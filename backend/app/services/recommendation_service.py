class RecommendationService:

    def __init__(self, store):
        self.store = store

    def generate_recommendation(
        self,
        evaluation: dict
    ) -> dict:

        evaluation_items = evaluation.get(
            "evaluation",
            []
        )

        if not evaluation_items:

            return {
                "recommendation":
                    "No recommendation",

                "reason":
                    "No evaluation data was provided.",

                "confidence": 0,

                "historical_evidence": []
            }

        historical_evidence = []

        records = self.store.get_all()

        for item in evaluation_items:

            field = item.get("field")

            proposed = item.get(
                "proposed"
            )

            if not field:
                continue

            field_history = []

            for record in records:

                historical_evaluation = (
                    record.get(
                        "evaluation",
                        []
                    )
                )

                for historical_item in (
                    historical_evaluation
                ):

                    if (
                        historical_item.get(
                            "field"
                        ) != field
                    ):
                        continue

                    field_history.append({
                        "value":
                            historical_item.get(
                                "proposed"
                            ),

                        "decision":
                            record.get(
                                "decision"
                            ),

                        "status":
                            historical_item.get(
                                "status"
                            ),

                        "record_id":
                            record.get(
                                "id"
                            )
                    })

            winning_values = [
                item["value"]
                for item in field_history
                if item["decision"] == "approved"
            ]

            losing_values = [
                item["value"]
                for item in field_history
                if item["decision"] == "rejected"
            ]

            historical_evidence.append({

                "field": field,

                "proposed": proposed,

                "history_found":
                    bool(field_history),

                "winning_values":
                    winning_values[:5],

                "losing_values":
                    losing_values[:5],

                "matches":
                    field_history[:5]
            })

        total = len(
            evaluation_items
        )

        green = sum(
            1
            for item in evaluation_items
            if item.get("status") == "green"
        )

        yellow = sum(
            1
            for item in evaluation_items
            if item.get("status") == "yellow"
        )

        red = sum(
            1
            for item in evaluation_items
            if item.get("status") == "red"
        )

        historical_wins = 0

        historical_losses = 0

        for evidence in historical_evidence:

            for match in evidence["matches"]:

                if match["decision"] == "approved":

                    historical_wins += 1

                elif match["decision"] == "rejected":

                    historical_losses += 1

        decision = evaluation.get(
            "decision"
        )

        if decision == "approved":

            recommendation = "Proceed"

            reason = (
                "The proposal satisfies "
                "the tender requirements."
            )

        elif decision == "needs_review":

            recommendation = "Review"

            reason = (
                "The proposal satisfies the "
                "mandatory requirements but "
                "contains values that require "
                "additional review."
            )

        else:

            recommendation = "Do not proceed"

            reason = (
                "The proposal does not satisfy "
                "one or more mandatory "
                "requirements."
            )

        if total == 0:

            confidence = 0

        else:

            compliance_score = (
                green +
                (yellow * 0.5)
            ) / total

            confidence = (
                compliance_score * 100
            )

        if historical_wins > 0:

            confidence += min(
                historical_wins * 2,
                10
            )

        if historical_losses > 0:

            confidence -= min(
                historical_losses * 2,
                10
            )

        confidence = round(
            max(
                0,
                min(100, confidence)
            ),
            2
        )

        return {

            "recommendation":
                recommendation,

            "reason":
                reason,

            "confidence":
                confidence,

            "historical_evidence":
                historical_evidence,

            "historical_summary": {
                "wins":
                    historical_wins,

                "losses":
                    historical_losses
            },

            "evaluation_summary": {
                "total": total,
                "green": green,
                "yellow": yellow,
                "red": red
            }
        }