import re


class RequirementExtractor:

    @staticmethod
    def extract(text: str) -> list[dict]:
        """
        Extract structured requirements
        from a tender document.
        """

        requirements = []

        text = " ".join(text.split())

        # -------------------------
        # EXPERIENCE
        # -------------------------

        experience_patterns = [
            r"(?:minimum|required|at\s+least|minimum\s+of)"
            r".{0,100}?(\d+)\s*(?:years?|yrs?)",

            r"(?:experience|experienced)"
            r".{0,100}?(\d+)\s*(?:years?|yrs?)"
        ]

        experience_value = None

        for pattern in experience_patterns:

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                experience_value = int(
                    match.group(1)
                )
                break

        if experience_value is not None:

            requirements.append({
                "field": "experience",
                "value": experience_value
            })

        # -------------------------
        # DELIVERY PERIOD
        # -------------------------

        delivery_patterns = [
            r"(?:delivery|completion|deliver)"
            r".{0,100}?(\d+)\s*(weeks?|months?|days?)",

            r"(?:within|in)"
            r".{0,50}?(\d+)\s*(weeks?|months?|days?)"
        ]

        delivery_value = None

        for pattern in delivery_patterns:

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:

                value = int(
                    match.group(1)
                )

                unit = match.group(2).lower()

                # Normalize everything to weeks
                if "day" in unit:
                    value = value / 7

                elif "month" in unit:
                    value = value * 4

                delivery_value = value

                break

        if delivery_value is not None:

            # Keep integer when possible
            if float(delivery_value).is_integer():
                delivery_value = int(
                    delivery_value
                )

            requirements.append({
                "field": "delivery_period",
                "value": delivery_value
            })

        # -------------------------
        # SUPPORT
        # -------------------------

        support_match = re.search(
            r"24\s*(?:x|/)\s*7",
            text,
            re.IGNORECASE
        )

        if support_match:

            requirements.append({
                "field": "support",
                "value": "24x7"
            })

        return requirements