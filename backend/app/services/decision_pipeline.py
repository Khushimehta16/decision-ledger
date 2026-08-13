from app.services.evaluation_service import EvaluationService
from app.services.recommendation_service import RecommendationService


class DecisionPipeline:

    def __init__(self, store):

        self.store = store

        self.evaluation_service = EvaluationService(
            store
        )

        self.recommendation_service = RecommendationService(
            store
        )

    def run(
        self,
        requirements: list[dict],
        proposal: list[dict]
    ) -> dict:

        evaluation_result = (
            self.evaluation_service.evaluate(
                requirements=requirements,
                proposal=proposal
            )
        )

        recommendation = (
            self.recommendation_service
            .generate_recommendation(
                evaluation_result
            )
        )

        decision = evaluation_result.get(
            "decision"
        )

        ledger = self.store.save({
            "tender_id": None,
            "proposal_id": None,
            "decision": decision,
            "evaluation": evaluation_result.get(
                "evaluation",
                []
            ),
            "summary": evaluation_result.get(
                "summary",
                {}
            ),
            "recommendation": recommendation,
            "reason": recommendation.get(
                "reason"
            )
        })

        return {
            "evaluation": evaluation_result.get(
                "evaluation",
                []
            ),
            "decision": decision,
            "summary": evaluation_result.get(
                "summary",
                {}
            ),
            "recommendation": recommendation,
            "ledger": ledger
        }