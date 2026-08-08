from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.documents import router as documents_router


app = FastAPI(title="Decision Ledger")


app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


app.include_router(documents_router)


@app.get("/")
def home():
    return {
        "message": "Decision Ledger API Running"
    }