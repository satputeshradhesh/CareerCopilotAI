from fastapi import FastAPI

from app.config.settings import PROJECT_NAME
from app.config.settings import VERSION

from app.database.database import init_database

from app.models import job

app = FastAPI(
    title=PROJECT_NAME,
    version=VERSION,
)


@app.on_event("startup")
async def startup():

    init_database()

    print("Database Ready")


@app.get("/")
def home():

    return {
        "project": PROJECT_NAME,
        "status": "Running",
        "version": VERSION,
    }