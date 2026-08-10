import re


class RequirementExtractor:

    @staticmethod
    def extract(text: str) -> list[dict]:
        requirements = []

        lines = text.splitlines()

        for line in lines:
            line = line.strip()

            if not line:
                continue

            # Detect numbered clauses
            match = re.match(
                r"^(\d+(?:\.\d+)*)[\.\)]?\s+(.+)",
                line
            )

            if match:
                requirements.append({
                    "clause_number": match.group(1),
                    "text": match.group(2).strip()
                })

        # If no numbered clauses were found,
        # treat meaningful lines as requirements.
        if not requirements:
            for index, line in enumerate(lines, start=1):
                line = line.strip()

                if len(line) > 20:
                    requirements.append({
                        "clause_number": str(index),
                        "text": line
                    })

        return requirements