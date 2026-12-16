
import os

from dotenv import load_dotenv

from backend.llm.providers.base import ModelProvider
from backend.llm.providers.gemini_provider import GeminiProvider
from backend.llm.providers.ollama_provider import OllamaProvider


def get_model_provider() -> ModelProvider:
    load_dotenv()

    provider_name = os.getenv("MODEL_PROVIDER", "gemini").lower()

    if provider_name == "gemini":
        return GeminiProvider()

    if provider_name == "ollama":
        return OllamaProvider()

    raise ValueError(
        f"Unsupported model provider: {provider_name}. "
        "Choose 'gemini' or 'ollama'."
    )
