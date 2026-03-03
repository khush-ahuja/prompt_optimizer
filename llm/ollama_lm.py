import requests
import dspy


class OllamaLM(dspy.LM):
    def __init__(self, model="llama3:8b", base_url="http://localhost:11434"):
        super().__init__(model=model)
        self.model = model
        self.base_url = base_url

    def forward(self, prompt=None, messages=None, **kwargs):
        if messages:
            prompt = "\n".join([m["content"] for m in messages])

        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        if "response" not in result:
            raise RuntimeError(f"Ollama error: {result}")

        text = result["response"]

        # Create fully DSPy-compatible response object
        class Response:
            def __init__(self, content, model_name):
                self.model = model_name
                self.choices = [
                    type(
                        "Choice",
                        (),
                        {
                            "message": type(
                                "Message",
                                (),
                                {"content": content}
                            )()
                        }
                    )()
                ]
                self.usage = {
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "total_tokens": 0
                }

        return Response(text, self.model)
