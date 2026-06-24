import json
from src.llm.chunker import TextChunker
from src.llm.fallback import LLMFallback
from src.llm.prompts import build_extraction_prompt


class LLMExtractor:

    def __init__(self):
        self.chunker = TextChunker()
        self.llm = LLMFallback()

    def extract_entities(self, text):

        chunks = self.chunker.chunk(text)

        results = []

        for chunk in chunks:

            prompt = build_extraction_prompt(chunk)

            response = self.llm.generate(prompt)

            if response:
                results.append(response)

        return self.merge_results(results)

    def merge_results(self, results):

        if not results:
            return {}

        merged = {
            "models_used": [],
            "entities": set(),
            "confidence": 0
        }

        for r in results:
            merged["models_used"].append(r["model"])
            merged["entities"].update(r["data"]["entities"])
            merged["confidence"] += r["data"]["confidence"]

        merged["entities"] = list(merged["entities"])
        merged["confidence"] /= len(results)

        return merged