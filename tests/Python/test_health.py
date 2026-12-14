from fastapi.testclient import TestClient

from backend.api.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_submit_research_question():
    payload = {
        "research_question": "Does age affect hypertension?",
        "dataset_columns": ["age", "hypertension", "sex"],
    }

    response = client.post("/research-questions", json=payload)

    assert response.status_code == 200
    assert response.json()["research_question"] == payload["research_question"]
    assert response.json()["dataset_columns"] == payload["dataset_columns"]