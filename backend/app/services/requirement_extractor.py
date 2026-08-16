import re


class RequirementExtractor:

    @staticmethod
    def extract_with_positions(pages: list[dict]) -> list[dict]:
        """
        Same fields as extract(), but works page-by-page using
        pdfplumber word data so each result includes a page number
        and bounding box for frontend highlighting.
        """

        requirements = []
        found_fields = set()

        field_patterns = {
            "experience": [
                r"(?:minimum|required|at\s+least|minimum\s+of)"
                r".{0,100}?(\d+)\s*(?:years?|yrs?)",
                r"(?:experience|experienced)"
                r".{0,100}?(\d+)\s*(?:years?|yrs?)",
            ],
            "delivery_period": [
                r"(?:delivery|completion|deliver)"
                r".{0,100}?(\d+)\s*(weeks?|months?|days?)",
                r"(?:within|in)"
                r".{0,50}?(\d+)\s*(weeks?|months?|days?)",
            ],
            "support": [
                r"24\s*(?:x|/)\s*7",
            ],
        }

        for page in pages:
            words = page["words"]
            page_number = page["page_number"]

            offsets = []
            parts = []
            cursor = 0

            for w in words:
                token = w["text"]
                start = cursor
                end = start + len(token)
                offsets.append((start, end, w))
                parts.append(token)
                cursor = end + 1

            page_text = " ".join(parts)

            for field, patterns in field_patterns.items():

                if field in found_fields:
                    continue

                for pattern in patterns:
                    match = re.search(pattern, page_text, re.IGNORECASE)

                    if not match:
                        continue

                    matched_words = [
                        w for (s, e, w) in offsets
                        if e > match.start() and s < match.end()
                    ]

                    if not matched_words:
                        continue

                    bbox = {
                        "x0": min(w["x0"] for w in matched_words),
                        "x1": max(w["x1"] for w in matched_words),
                        "top": min(w["top"] for w in matched_words),
                        "bottom": max(w["bottom"] for w in matched_words),
                    }

                    if field == "experience":
                        value = int(match.group(1))

                    elif field == "delivery_period":
                        value = int(match.group(1))
                        unit = match.group(2).lower()
                        if "day" in unit:
                            value = value / 7
                        elif "month" in unit:
                            value = value * 4
                        if float(value).is_integer():
                            value = int(value)

                    else:
                        value = "24x7"

                    requirements.append({
                        "field": field,
                        "value": value,
                        "page": page_number,
                        "bbox": bbox,
                    })

                    found_fields.add(field)
                    break

        return requirements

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