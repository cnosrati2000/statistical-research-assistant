import os

from dotenv import load_dotenv
from google import genai

from backend.llm.providers.base import ModelProvider


class GeminiProvider(ModelProvider):
    def __init__(
        self,
        model: str = "gemini-3.5-flash-lite",
    ) -> None:
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY was not found. Check your .env file."
            )

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate_response(self, prompt: str) -> str:
        interaction = self.client.interactions.create(
            model=self.model,
            input=prompt,
            store=False,
        )

        if not interaction.output_text:
            raise RuntimeError("Gemini returned an empty response.")

        return interaction.output_text