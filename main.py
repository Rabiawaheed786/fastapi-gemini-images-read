# main.py
from fastapi import FastAPI
from src.routes.analyse import router as analyse_router

app = FastAPI(
    title="My FastAPI Application",
    description="This is a sample FastAPI application with a custom title and description.",
)

app.include_router(analyse_router)


@app.get("/")
async def read_root():
    return {
        "endpoint": {
            "POST /analyse": "upload an image for response",
            "GET /analyse/{id}": "retrieve a specific analysis by its ID",
        }
    }