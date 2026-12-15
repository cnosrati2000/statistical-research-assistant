from backend.llm.providers.base import ModelProvider


class ResearchAssistant:
    def __init__(self, model_provider: ModelProvider) -> None:
        self.model_provider = model_provider

    def create_analysis_plan(
        self,
        research_question: str,
        dataset_columns: list[str],
    ) -> str:
        prompt = f"""
        You are an educational statistical research assistant.

        Help a student develop a preliminary statistical analysis plan.

        Research question:
        {research_question}

        Available dataset columns:
        {", ".join(dataset_columns)}

        Provide:
        1. Your understanding of the research question.
        2. The outcome and explanatory variables you would need.
        3. Potential statistical methods and why they may be appropriate.
        4. Statistical assumptions that should be evaluated.
        5. Additional information needed before selecting a final method.

        Important:
        - Do not invent information about the dataset.
        - Clearly identify uncertainty and missing information.
        - Do not execute statistical analyses.
        - Explain concepts in a way a student can understand.
        """

        return self.model_provider.generate_response(prompt)