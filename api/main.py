from fastapi import FastAPI

from database.db import engine
from database.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Competitor Price Intelligence API",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "status": "success",
        "message": "API is running"
    }