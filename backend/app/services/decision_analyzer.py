class DecisionAnalyzer:

    @staticmethod
    def analyze(
        recommendation: dict
    ) -> dict:

        confidence = recommendation.get(
            "confidence",
            0
        )

        if confidence >= 70:
            risk = "Low"

        elif confidence >= 40:
            risk = "Medium"

        else:
            risk = "High"

        return {
            "decision": recommendation.get(
                "recommendation",
                "No recommendation"
            ),
            "confidence": confidence,
            "risk": risk,
            "reason": recommendation.get(
                "reason",
                "No reasoning available."
            ),
            "similar_decisions": recommendation.get(
                "similar_decisions",
                []
            )
        }