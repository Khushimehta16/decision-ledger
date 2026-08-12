from app.services.store import decision_store
from app.services.evaluation_service import EvaluationService
from app.services.recommendation_service import RecommendationService


class DecisionPipeline:

    def __init__(self):

        self.evaluation_service = EvaluationService(
            decision_store
        )

        self.recommendation_service = RecommendationService(
            decision_store
        )


    def run(
        self,
        requirements: list[dict],
        proposal: list[dict],
        tender_id: str | None = None,
        proposal_id: str | None = None
    ) -> dict:

        # Stage 1
        evaluation = self.evaluation_service.evaluate(
            requirements,
            proposal
        )


        # Stage 2
        recommendation = (
            self.recommendation_service
            .generate_recommendation(
                evaluation
            )
        )


        # Stage 3
        ledger_record = decision_store.save({

            "tender_id": tender_id,

            "proposal_id": proposal_id,

            "decision": evaluation[
                "decision"
            ],

            "evaluation": evaluation[
                "evaluation"
            ],

            "summary": evaluation[
                "summary"
            ],

            "recommendation": recommendation,

            "reason": recommendation[
                "reason"
            ]
        })


        return {

            "evaluation": evaluation[
                "evaluation"
            ],

            "decision": evaluation[
                "decision"
            ],

            "summary": evaluation[
                "summary"
            ],

            "recommendation": recommendation,

            "ledger": ledger_record
        }