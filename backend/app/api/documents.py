from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_reader import DocumentReader
from app.services.requirement_extractor import RequirementExtractor


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


UPLOAD_DIR = Path("app/uploads")
UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True
)


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):
    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed."
        )

    document_id = str(uuid4())

    filename = f"{document_id}{extension}"

    file_path = UPLOAD_DIR / filename

    content = await file.read()

    with open(file_path, "wb") as buffer:
        buffer.write(content)

    try:
        extracted_text = DocumentReader.extract_text(
            str(file_path)
        )

        requirements = RequirementExtractor.extract(
            extracted_text
        )

    except Exception as error:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=400,
            detail=f"Unable to process document: {str(error)}"
        )

    return {
        "message": "Document processed successfully",
        "document_id": document_id,
        "filename": file.filename,
        "file_type": extension,
        "text_length": len(extracted_text),
        "requirements": requirements
    }