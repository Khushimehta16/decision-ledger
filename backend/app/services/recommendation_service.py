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
                "recommendation": "No recommendation",
                "reason": "No evaluation data was provided.",
                "confidence": 0,
                "historical_evidence": [],
                "historical_summary": {
                    "wins": 0,
                    "losses": 0
                },
                "evaluation_summary": {
                    "total": 0,
                    "green": 0,
                    "yellow": 0,
                    "red": 0
                }
            }

        # =====================================================
        # 1. GET HISTORICAL DECISIONS ONLY
        # =====================================================

        records = self.store.get_all()

        historical_records = [
            record
            for record in records
            if record.get("outcome") in {
                "won",
                "lost"
            }
            and record.get("fields")
        ]

        # =====================================================
        # 2. BUILD HISTORICAL EVIDENCE
        # =====================================================

        historical_evidence = []

        for item in evaluation_items:

            field = item.get("field")
            proposed = item.get("proposed")

            if not field:
                continue

            winning_values = []
            losing_values = []
            matches = []

            for record in historical_records:

                outcome = record.get("outcome")

                for historical_field in record.get(
                    "fields",
                    []
                ):

                    if historical_field.get("field") != field:
                        continue

                    value = historical_field.get(
                        "value"
                    )

                    match = {
                        "value": value,
                        "outcome": outcome,
                        "decision": record.get(
                            "decision"
                        ),
                        "record_id": record.get(
                            "id"
                        )
                    }

                    matches.append(match)

                    if outcome == "won":
                        winning_values.append(value)

                    elif outcome == "lost":
                        losing_values.append(value)

            historical_evidence.append({
                "field": field,
                "proposed": proposed,
                "history_found": bool(matches),
                "winning_values": winning_values,
                "losing_values": losing_values,
                "matches": matches[:5]
            })

        # =====================================================
        # 3. COUNT HISTORICAL WINS / LOSSES
        # =====================================================

        historical_wins = sum(
            1
            for record in historical_records
            if record.get("outcome") == "won"
        )

        historical_losses = sum(
            1
            for record in historical_records
            if record.get("outcome") == "lost"
        )

        # =====================================================
        # 4. CURRENT EVALUATION SUMMARY
        # =====================================================

        total = len(evaluation_items)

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

        # =====================================================
        # 5. DECISION
        # =====================================================

        decision = evaluation.get(
            "decision"
        )

        if decision == "approved":

            recommendation = "Proceed"

            reason = (
                "The proposal satisfies the tender "
                "requirements and aligns with "
                "historical decisions."
            )

        elif decision == "needs_review":

            recommendation = "Review"

            reason = (
                "The proposal satisfies the mandatory "
                "requirements but contains values "
                "that require additional review."
            )

        else:

            recommendation = "Do not proceed"

            reason = (
                "The proposal does not satisfy one "
                "or more mandatory requirements."
            )

        # =====================================================
        # 6. CONFIDENCE
        # =====================================================

        if total == 0:

            confidence = 0

        else:

            confidence = (
                (
                    green
                    + (yellow * 0.5)
                )
                / total
                * 100
            )

        confidence = round(
            max(0, min(100, confidence)),
            2
        )

        # =====================================================
        # 7. RETURN
        # =====================================================

        return {
            "recommendation": recommendation,

            "reason": reason,

            "confidence": confidence,

            "historical_evidence": historical_evidence,

            "historical_summary": {
                "wins": historical_wins,
                "losses": historical_losses
            },

            "evaluation_summary": {
                "total": total,
                "green": green,
                "yellow": yellow,
                "red": red
            }
        }