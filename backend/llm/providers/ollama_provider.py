import ollama


class OllamaProvider:
    def __init__(
        self,
        model: str = "qwen3.5-9b-8k:latest",
    ):
        self.model = model

    def generate_response(self, prompt: str) -> str:
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.message.content