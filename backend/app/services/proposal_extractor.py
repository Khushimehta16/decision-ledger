import re


class ProposalExtractor:

    @staticmethod
    def extract(text: str) -> list[dict]:

        text = " ".join(text.split())

        proposal = []

        # -------------------------
        # EXPERIENCE
        # -------------------------

        experience_patterns = [
            r"(?:experience|experienced)"
            r".{0,100}?(\d+)\s*(?:years?|yrs?)",

            r"(?:we\s+have|has|having)"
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

            proposal.append({
                "field": "experience",
                "value": experience_value
            })

        # -------------------------
        # DELIVERY PERIOD
        # -------------------------

        delivery_patterns = [
            r"(?:delivery|deliver|completion)"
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

                # Normalize to weeks
                if "day" in unit:
                    value = value / 7

                elif "month" in unit:
                    value = value * 4

                delivery_value = value

                break

        if delivery_value is not None:

            if float(delivery_value).is_integer():
                delivery_value = int(
                    delivery_value
                )

            proposal.append({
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

            proposal.append({
                "field": "support",
                "value": "24x7"
            })

        return proposal