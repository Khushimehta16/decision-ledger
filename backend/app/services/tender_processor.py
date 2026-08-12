from app.services.document_reader import DocumentReader
from app.services.requirement_extractor import RequirementExtractor


class TenderProcessor:

    @staticmethod
    def process(file_path: str) -> dict:

        text = DocumentReader.extract_text(
            file_path
        )

        requirements = RequirementExtractor.extract(
            text
        )

        return {
            "text": text,
            "requirements": requirements
        }