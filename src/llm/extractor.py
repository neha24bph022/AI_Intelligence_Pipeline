import json


class LLMExtractor:


    def extract_entities(self, text):

        result = {

            "organization": None,

            "product": None,

            "technology": None,

            "confidence": 0.0

        }


        text_lower = text.lower()


        if "openai" in text_lower:

            result["organization"] = "OpenAI"


        if "chatgpt" in text_lower:

            result["product"] = "ChatGPT"


        if "ai" in text_lower:

            result["technology"] = "Artificial Intelligence"


        result["confidence"] = 0.85


        return result




if __name__=="__main__":


    extractor = LLMExtractor()


    text = """
    OpenAI developed ChatGPT using
    advanced Artificial Intelligence models.
    """


    print(
        json.dumps(
            extractor.extract_entities(text),
            indent=4
        )
    )