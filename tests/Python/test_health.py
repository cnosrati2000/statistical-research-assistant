
from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)



class FakeProvider:
    def generate_response(self, prompt: str) -> str:
        return """
        {
            "research_question_interpretation": "Assess the association between age and hypertension.",
            "study_design_uncertainty": "The study design is unknown.",
            "variables": [
                {
                    "name": "hypertension",
                    "role": "outcome",
                    "data_type": "binary",
                    "rationale": "The outcome is hypertension status."
                },
                {
                    "name": "age",
                    "role": "primary_predictor",
                    "data_type": "continuous",
                    "rationale": "Age is the primary explanatory variable."
                }
            ],
            "candidate_methods": [
                {
                    "name": "Logistic regression",
                    "rationale": "A candidate method for a binary outcome.",
                    "conditions": ["The outcome is coded as two categories."]
                }
            ],
            "assumptions": [
                {
                    "name": "Independence of observations",
                    "why_it_matters": "Dependent observations require a different approach.",
                    "how_to_check": "Review the study design and repeated measurements."
                }
            ],
            "additional_information_needed": ["Study design"],
            "cautions": ["Association does not establish causation."]
        }
        """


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

    result = response.json()["analysis_plan"]

    assert result["variables"][0]["name"] == "hypertension"
    assert result["candidate_methods"][0]["name"] == "Logistic regression"

def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_invalid_research_question():
    payload = {
        "research_question": "Short",
        "dataset_columns": ["age", "hypertension"],
    }

    response = client.post("/research-questions", json=payload)

    assert response.status_code == 422