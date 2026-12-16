
import pytest
from pydantic import ValidationError

from backend.agents.schemas import AnalysisPlan


def test_valid_analysis_plan():
    plan = AnalysisPlan(
        research_question_interpretation="Assess the association between age and hypertension.",
        study_design_uncertainty="Cross-sectional or longitudinal.",
        variables=[
            {
                "name": "hypertension",
                "role": "outcome",
                "data_type": "binary",
                "rationale": "The outcome is yes/no.",
            },
            {
                "name": "age",
                "role": "primary_predictor",
                "data_type": "continuous",
                "rationale": "Age is the primary explanatory variable.",
            },
        ],
        candidate_methods=[
            {
                "name": "Logistic regression",
                "rationale": "Suitable for a binary outcome.",
                "conditions": ["Independent observations"],
            }
        ],
        assumptions=[
            {
                "name": "Linearity of the logit",
                "why_it_matters": "Age may have a nonlinear association with the log-odds.",
                "how_to_check": "Examine spline terms or other functional forms.",
            }
        ],
        additional_information_needed=["Study design"],
        cautions=["Association does not establish causation."],
    )

    assert plan.variables[0].name == "hypertension"
    assert plan.candidate_methods[0].name == "Logistic regression"


def test_invalid_variable_role():
    with pytest.raises(ValidationError):
        AnalysisPlan(
            research_question_interpretation="Test question.",
            study_design_uncertainty="Unknown.",
            variables=[
                {
                    "name": "age",
                    "role": "main_variable",
                    "data_type": "continuous",
                    "rationale": "Test.",
                }
            ],
            candidate_methods=[],
            assumptions=[],
            additional_information_needed=[],
            cautions=[],
        )
