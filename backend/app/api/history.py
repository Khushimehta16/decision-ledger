from fastapi import APIRouter

from app.services.store import decision_store


router = APIRouter(
    prefix="/history",
    tags=["Decision History"]
)


@router.get("/")
def get_history():

    return {
        "count": len(
            decision_store.get_all()
        ),
        "records": decision_store.get_all()
    }


@router.get("/wins")
def get_wins():

    records = (
        decision_store
        .find_by_decision("approved")
    )

    return {
        "count": len(records),
        "records": records
    }


@router.get("/losses")
def get_losses():

    records = (
        decision_store
        .find_by_decision("rejected")
    )

    return {
        "count": len(records),
        "records": records
    }


@router.get("/reviews")
def get_reviews():

    records = (
        decision_store
        .find_by_decision("needs_review")
    )

    return {
        "count": len(records),
        "records": records
    }