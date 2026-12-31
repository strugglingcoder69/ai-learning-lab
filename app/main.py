from fastapi import FastAPI
from app.api.tokenization import router as tokenization_router

app = FastAPI(
    title="AI Learning Lab API",
    description="Modular FastAPI repo for learning LLM concepts",
    version="0.1.0",
)

app.include_router(tokenization_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}


