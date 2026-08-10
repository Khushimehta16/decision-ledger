from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.companies import router as companies_router
from app.api.tenders import router as tenders_router
from app.api.requirements import router as requirements_router
from app.api.proposals import router as proposals_router
from app.api.decisions import router as decisions_router
from app.api.evaluate import router as evaluate_router
from app.api.recommendations import router as recommendations_router

app = FastAPI(title="Decision Ledger")


app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


app.include_router(companies_router)
app.include_router(tenders_router)
app.include_router(requirements_router)
app.include_router(proposals_router)
app.include_router(decisions_router)
app.include_router(evaluate_router)
app.include_router(recommendations_router)  

@app.get("/")
def home():
    return {
        "message": "Decision Ledger API Running"
    }