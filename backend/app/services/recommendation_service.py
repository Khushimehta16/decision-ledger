from app.services.decision_memory import DecisionMemory


class RecommendationService:

    def __init__(self):
        self.memory_service = DecisionMemory()

    def generate_recommendation(
        self,
        requirement: str,
        memories: list[dict]
    ) -> dict:

        matches = self.memory_service.find_similar(
            requirement,
            memories
        )

        if not matches:
            return {
                "recommendation": "No recommendation",
                "reason": "No similar past decision was found.",
                "confidence": 0,
                "similar_decisions": []
            }

        best_match = matches[0]

        total_matches = len(matches)

        confidence = min(
            100,
            best_match["similarity_score"] * 20
        )

        return {
            "recommendation": best_match["decision"],
            "reason": best_match["reason"],
            "confidence": confidence,
            "similar_decisions": matches[:5],
            "matched_count": total_matches
        }