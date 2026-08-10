from typing import Optional


class DecisionMemory:

    def create_memory(
        self,
        requirement: str,
        decision: str,
        reason: str,
        context: Optional[str] = None
    ) -> dict:

        return {
            "requirement": requirement,
            "decision": decision,
            "reason": reason,
            "context": context
        }

    def find_similar(
        self,
        requirement: str,
        memories: list[dict]
    ) -> list[dict]:

        requirement_words = set(
            requirement.lower().split()
        )

        matches = []

        for memory in memories:

            memory_words = set(
                memory["requirement"]
                .lower()
                .split()
            )

            common_words = (
                requirement_words & memory_words
            )

            if common_words:

                score = len(common_words)

                matches.append({
                    **memory,
                    "similarity_score": score
                })

        matches.sort(
            key=lambda item: item["similarity_score"],
            reverse=True
        )

        return matches