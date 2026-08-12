from app.services.document_reader import DocumentReader
from app.services.proposal_extractor import ProposalExtractor


class ProposalProcessor:

    @staticmethod
    def process(file_path: str) -> dict:

        text = DocumentReader.extract_text(
            file_path
        )

        proposal = ProposalExtractor.extract(
            text
        )

        return {
            "text": text,
            "proposal": proposal
        }