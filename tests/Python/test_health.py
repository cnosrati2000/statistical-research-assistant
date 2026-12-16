
from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


class FakeProvider:
    """A predictable provider for automated tests."""

    def generate_response(self, prompt: str) -> str:
        return "Mock analysis plan for testing."


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_submit_research_question(monkeypatch):
    monkeypatch.setattr(
        "backend.api.main.get_model_provider",
        lambda: FakeProvider(),
    )

    payload = {
        "research_question": "Does age affect hypertension?",
        "dataset_columns": ["age", "hypertension", "sex"],
    }

    response = client.post("/research-questions", json=payload)

    assert response.status_code == 200
    assert response.json() == {
        "message": "Analysis plan generated successfully",
        "analysis_plan": "Mock analysis plan for testing.",
    }


def test_invalid_research_question():
    payload = {
        "research_question": "Age?",
        "dataset_columns": ["age"],
    }

    response = client.post("/research-questions", json=payload)

    assert response.status_code == 422
