from fastapi import FastAPI
from pydantic import BaseModel, Field


class ResearchQuestionRequest(BaseModel):
    research_question: str = Field(min_length=10, max_length=2000)
    dataset_columns: list[str] = Field(min_length=1)


app = FastAPI(
    title="Statistical Research Assistant API",
    description="API for an AI-powered statistical research assistant.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/research-questions")
def submit_research_question(
    request: ResearchQuestionRequest,
) -> dict:
    return {
        "message": "Research question received",
        "research_question": request.research_question,
        "dataset_columns": request.dataset_columns,
    }