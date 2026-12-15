from abc import ABC, abstractmethod


class ModelProvider(ABC):

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Generate a response using the configured language model."""
        raise NotImplementedError