from fastapi import FastAPI

from app.api.tenders import (
    router as tenders_router
)

from app.api.tender_processing import (
    router as tender_processing_router
)

from app.api.proposals import (
    router as proposals_router
)

from app.api.proposal_processing import (
    router as proposal_processing_router
)

from app.api.evaluate import (
    router as evaluate_router
)

from app.api.decisions import (
    router as decisions_router
)

from app.api.recommendations import (
    router as recommendations_router
)

from app.api.comparison import (
    router as comparison_router
)

from app.api.decision_ledger import (
    router as decision_ledger_router
)

from app.api.pipeline import (
    router as pipeline_router
)

from app.api.pipeline_upload import (
    router as pipeline_upload_router
)

from app.api.history import (
    router as history_router
)


app = FastAPI(
    title="Decision Ledger",
    version="1.0.0"
)


# =====================================================
# TENDER APIs
# =====================================================

app.include_router(
    tenders_router
)

app.include_router(
    tender_processing_router
)


# =====================================================
# PROPOSAL APIs
# =====================================================

app.include_router(
    proposals_router
)

app.include_router(
    proposal_processing_router
)


# =====================================================
# EVALUATION / DECISION
# =====================================================

app.include_router(
    evaluate_router
)

app.include_router(
    decisions_router
)

app.include_router(
    recommendations_router
)


# =====================================================
# COMPARISON
# =====================================================

app.include_router(
    comparison_router
)


# =====================================================
# DECISION LEDGER
# =====================================================

app.include_router(
    decision_ledger_router
)


# =====================================================
# PIPELINE
# =====================================================

app.include_router(
    pipeline_router
)

app.include_router(
    pipeline_upload_router
)


# =====================================================
# HISTORY
# =====================================================

app.include_router(
    history_router
)


@app.get("/")
def home():

    return {
        "message":
            "Decision Ledger API Running"
    }