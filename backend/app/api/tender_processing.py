from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_reader import DocumentReader
from app.services.extraction_service import ExtractionService
from app.services.normalization_service import NormalizationService


router = APIRouter(
    prefix="/tenders",
    tags=["Tender Processing"]
)


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx"
}


@router.post("/process")
async def process_tender(
    file: UploadFile = File(...)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed."
        )

    content = await file.read()

    temporary_path = None

    try:

        with NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temporary_file:

            temporary_file.write(content)
            temporary_path = Path(
                temporary_file.name
            )

        # Stage 1 + 2: INGEST / EXTRACT
        text = DocumentReader.extract_text(
            str(temporary_path)
        )

        # Stage 3: NORMALIZE
        extracted_requirements = (
            ExtractionService.extract_requirements(text)
        )

        requirements = (
            NormalizationService.normalize(
                extracted_requirements
            )
        )

        return {
            "filename": file.filename,
            "file_type": extension,
            "text_length": len(text),
            "requirements": requirements,
            "text": text
        }

    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=f"Unable to process tender: {str(error)}"
        )

    finally:

        if temporary_path:
            temporary_path.unlink(
                missing_ok=True
            )