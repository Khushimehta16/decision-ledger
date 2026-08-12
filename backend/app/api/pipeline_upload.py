from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.tender_processor import TenderProcessor
from app.services.decision_pipeline import DecisionPipeline


router = APIRouter(
    prefix="/pipeline",
    tags=["Decision Pipeline"]
)


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx"
}


pipeline = DecisionPipeline()


@router.post("/upload")
async def upload_tender(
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

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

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

        # -----------------------------
        # EXTRACT TENDER REQUIREMENTS
        # -----------------------------

        tender_result = TenderProcessor.process(
            str(temporary_path)
        )

        requirements = tender_result["requirements"]

        if not requirements:
            raise HTTPException(
                status_code=400,
                detail="No requirements could be extracted from the tender."
            )

        return {
            "filename": file.filename,
            "file_type": extension,
            "text_length": len(
                tender_result["text"]
            ),
            "requirements": requirements
        }

    except HTTPException:
        raise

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