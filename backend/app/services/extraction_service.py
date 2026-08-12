import re


class ExtractionService:

    @staticmethod
    def extract_requirements(text: str) -> list[dict]:
        """
        Extract known requirement patterns from tender text.
        """

        requirements = []

        # Experience
        experience_match = re.search(
            r"(?:at least|minimum|more than)\s+(\d+)\s+years?\s+(?:of\s+)?experience",
            text,
            re.IGNORECASE
        )

        if experience_match:
            requirements.append({
                "field": "experience",
                "value": int(experience_match.group(1)),
                "unit": "years",
                "category": "technical",
                "source_text": experience_match.group(0)
            })

        # Delivery period
        delivery_match = re.search(
            r"(?:delivery|completion).*?"
            r"(?:within|maximum|not exceed|up to)\s+(\d+)\s+weeks?",
            text,
            re.IGNORECASE
        )

        if delivery_match:
            requirements.append({
                "field": "delivery_period",
                "value": int(delivery_match.group(1)),
                "unit": "weeks",
                "category": "delivery",
                "source_text": delivery_match.group(0)
            })

        # Support
        support_match = re.search(
            r"(\d+x\d+)\s*(?:support|technical support)?",
            text,
            re.IGNORECASE
        )

        if support_match:
            requirements.append({
                "field": "support",
                "value": support_match.group(1),
                "category": "support",
                "source_text": support_match.group(0)
            })

        return requirements