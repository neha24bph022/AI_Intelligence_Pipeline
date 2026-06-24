import random


class LLMFallback:

    def __init__(self):
        self.models = ["gemini", "groq", "deepseek"]

    def simulate_call(self, model, prompt):

        success_rate = {
            "gemini": 0.6,
            "groq": 0.7,
            "deepseek": 0.8
        }

        if random.random() > success_rate[model]:
            raise Exception(f"{model} failed")

        return {
            "model": model,
            "data": {
                "entities": self.extract(prompt),
                "confidence": round(random.uniform(0.75, 0.95), 2)
            }
        }

    def extract(self, prompt):
        return ["OpenAI", "AI Research", "Machine Learning"]

    def generate(self, prompt):

        for model in self.models:

            try:
                result = self.simulate_call(model, prompt)

                result["debug"] = {
                    "attempted_models": self.models,
                    "selected_model": model,
                    "status": "success"
                }

                return result

            except Exception:
                continue

        return {
            "model": "none",
            "data": {
                "entities": [],
                "confidence": 0.0
            },
            "debug": {
                "attempted_models": self.models,
                "selected_model": None,
                "status": "failed"
            }
        }