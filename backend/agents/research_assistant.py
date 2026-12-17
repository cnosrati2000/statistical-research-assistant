
import json

from pydantic import BaseModel, Field

from backend.agents.schemas import AnalysisPlan
from backend.llm.providers.base import ModelProvider


class ResearchAssistant:
    def __init__(self, model_provider: ModelProvider) -> None:
        self.model_provider = model_provider

    def create_analysis_plan(
        self,
        research_question: str,
        dataset_columns: list[str],
    ) -> AnalysisPlan:
        schema = AnalysisPlan.model_json_schema()

        prompt = f"""
You are an educational statistical research assistant.

Develop a preliminary statistical analysis plan for the student.

Research question:
{research_question}

Available dataset columns:
{", ".join(dataset_columns)}

Return ONLY a valid JSON object matching this JSON schema:
{json.dumps(schema, indent=2)}

Instructions:
- Do not invent information about the dataset.
- Clearly identify uncertainty and missing information.
- Do not execute statistical analyses.
- Explain concepts in student-friendly language.
- Include appropriate statistical methods and their conditions.
- Distinguish association from causation.
- Do not assume a study design that has not been provided.
- Do not include Markdown fences or text outside the JSON object.
"""

        response = self.model_provider.generate_response(prompt)

        return AnalysisPlan.model_validate_json(response)

class ResearchQuestionResponse(BaseModel):
    message: str
    analysis_plan: AnalysisPlan
