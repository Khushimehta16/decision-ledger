from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.tender_processor import TenderProcessor
from app.services.proposal_processor import ProposalProcessor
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


@router.post("/process")
async def process_documents(
    tender_file: UploadFile = File(...),
    proposal_file: UploadFile = File(...)
):

    tender_path = None
    proposal_path = None

    try:

        # =====================================================
        # 1. VALIDATE TENDER
        # =====================================================

        if not tender_file.filename:
            raise HTTPException(
                status_code=400,
                detail="Tender filename is required."
            )

        tender_extension = Path(
            tender_file.filename
        ).suffix.lower()

        if tender_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Tender must be PDF or DOCX."
            )


        # =====================================================
        # 2. VALIDATE PROPOSAL
        # =====================================================

        if not proposal_file.filename:
            raise HTTPException(
                status_code=400,
                detail="Proposal filename is required."
            )

        proposal_extension = Path(
            proposal_file.filename
        ).suffix.lower()

        if proposal_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Proposal must be PDF or DOCX."
            )


        # =====================================================
        # 3. READ DOCUMENTS
        # =====================================================

        tender_content = await tender_file.read()
        proposal_content = await proposal_file.read()

        if not tender_content:
            raise HTTPException(
                status_code=400,
                detail="Tender file is empty."
            )

        if not proposal_content:
            raise HTTPException(
                status_code=400,
                detail="Proposal file is empty."
            )


        # =====================================================
        # 4. CREATE TEMPORARY TENDER FILE
        # =====================================================

        with NamedTemporaryFile(
            delete=False,
            suffix=tender_extension
        ) as temporary_tender:

            temporary_tender.write(
                tender_content
            )

            tender_path = Path(
                temporary_tender.name
            )


        # =====================================================
        # 5. CREATE TEMPORARY PROPOSAL FILE
        # =====================================================

        with NamedTemporaryFile(
            delete=False,
            suffix=proposal_extension
        ) as temporary_proposal:

            temporary_proposal.write(
                proposal_content
            )

            proposal_path = Path(
                temporary_proposal.name
            )


        # =====================================================
        # 6. EXTRACT TENDER REQUIREMENTS
        # =====================================================

        tender_result = TenderProcessor.process(
            str(tender_path)
        )

        requirements = tender_result[
            "requirements"
        ]


        if not requirements:
            raise HTTPException(
                status_code=400,
                detail=(
                    "No requirements could be "
                    "extracted from the tender."
                )
            )


        # =====================================================
        # 7. EXTRACT PROPOSAL VALUES
        # =====================================================

        proposal_result = ProposalProcessor.process(
            str(proposal_path)
        )

        proposal = proposal_result[
            "proposal"
        ]


        if not proposal:
            raise HTTPException(
                status_code=400,
                detail=(
                    "No proposal values could be "
                    "extracted from the proposal."
                )
            )


        # =====================================================
        # 8. RUN DECISION PIPELINE
        # =====================================================

        pipeline_result = pipeline.run(
            requirements=requirements,
            proposal=proposal
        )


        # =====================================================
        # 9. RETURN COMPLETE RESULT
        # =====================================================

        return {
            "tender": {
                "filename": tender_file.filename,
                "requirements": requirements
            },

            "proposal": {
                "filename": proposal_file.filename,
                "values": proposal
            },

            "evaluation": pipeline_result[
                "evaluation"
            ],

            "decision": pipeline_result[
                "decision"
            ],

            "summary": pipeline_result[
                "summary"
            ],

            "recommendation": pipeline_result[
                "recommendation"
            ],

            "ledger": pipeline_result[
                "ledger"
            ],

            "message": (
                "Tender and proposal were processed "
                "through the complete decision pipeline."
            )
        }


    except HTTPException:
        raise


    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=(
                f"Unable to process documents: {str(error)}"
            )
        )


    finally:

        if tender_path:
            tender_path.unlink(
                missing_ok=True
            )

        if proposal_path:
            proposal_path.unlink(
                missing_ok=True
            )