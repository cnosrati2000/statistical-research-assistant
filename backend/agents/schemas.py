
from typing import Literal

from pydantic import BaseModel, Field


class VariableSpec(BaseModel):
    name: str
    role: Literal["outcome", "primary_predictor", "covariate"]
    data_type: Literal[
        "continuous",
        "categorical",
        "binary",
        "ordinal",
        "count",
        "date",
        "unknown",
    ]
    rationale: str


class MethodCandidate(BaseModel):
    name: str
    rationale: str
    conditions: list[str]


class Assumption(BaseModel):
    name: str
    why_it_matters: str
    how_to_check: str


class AnalysisPlan(BaseModel):
    research_question_interpretation: str
    study_design_uncertainty: str
    variables: list[VariableSpec]
    candidate_methods: list[MethodCandidate]
    assumptions: list[Assumption]
    additional_information_needed: list[str]
    cautions: list[str]
