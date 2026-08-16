from app.services.document_reader import DocumentReader
from app.services.requirement_extractor import RequirementExtractor


class TenderProcessor:

    @staticmethod
    def process(file_path: str) -> dict:

        text = DocumentReader.extract_text(file_path)
        pages = DocumentReader.extract_pages_with_words(file_path)

        if pages:
            requirements = RequirementExtractor.extract_with_positions(pages)

            # Fallback: if the position-aware pass found nothing
            # (e.g. an unusual PDF layout), don't regress to zero
            # results — fall back to the plain-text method.
            if not requirements:
                requirements = RequirementExtractor.extract(text)
        else:
            requirements = RequirementExtractor.extract(text)

        return {
            "text": text,
            "requirements": requirements
        }