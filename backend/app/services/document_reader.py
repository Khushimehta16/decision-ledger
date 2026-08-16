from pathlib import Path

from pypdf import PdfReader
from docx import Document
import pdfplumber


class DocumentReader:

    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extract text from PDF or DOCX files.
        """

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return DocumentReader._read_pdf(file_path)

        if extension == ".docx":
            return DocumentReader._read_docx(file_path)

        raise ValueError(
            "Only PDF and DOCX files are supported."
        )

    @staticmethod
    def _read_pdf(file_path: str) -> str:

        reader = PdfReader(file_path)

        pages = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(pages)

    @staticmethod
    def _read_docx(file_path: str) -> str:

        document = Document(file_path)

        paragraphs = []

        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)

    @staticmethod
    def extract_pages_with_words(file_path: str) -> list[dict] | None:
        """
        PDF only — returns per-page word positions for highlighting.
        Returns None for DOCX, since python-docx has no reliable
        page/position concept to hook into.
        """

        extension = Path(file_path).suffix.lower()

        if extension != ".pdf":
            return None

        pages = []

        with pdfplumber.open(file_path) as pdf:
            for page_number, page in enumerate(pdf.pages, start=1):
                words = page.extract_words()
                pages.append({
                    "page_number": page_number,
                    "words": words
                })

        return pages