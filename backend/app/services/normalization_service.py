from app.schemas.requirement import Requirement


class NormalizationService:

    @staticmethod
    def normalize(
        extracted_requirements: list[dict]
    ) -> list[dict]:

        normalized = []

        for requirement in extracted_requirements:

            normalized_requirement = Requirement(
                field=requirement["field"],
                value=requirement["value"],
                unit=requirement.get("unit"),
                category=requirement.get("category"),
                source_text=requirement.get("source_text")
            )

            normalized.append(
                normalized_requirement.model_dump()
            )

        return normalized