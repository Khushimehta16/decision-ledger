from pathlib import Path

from pypdf import PdfReader
from docx import Document


class DocumentReader:

    @staticmethod
    def extract_text(file_path: str) -> str:
        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return DocumentReader._read_pdf(file_path)

        if extension == ".docx":
            return DocumentReader._read_docx(file_path)

        if extension == ".txt":
            return DocumentReader._read_txt(file_path)

        raise ValueError(
            f"Unsupported file type: {extension}"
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
    def _read_txt(file_path: str) -> str:
        return Path(file_path).read_text(
            encoding="utf-8"
        )