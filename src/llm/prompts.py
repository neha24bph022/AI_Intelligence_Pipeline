def build_extraction_prompt(text):

    return f"""
You are an AI data extraction system.

Extract structured information from the following content:

TEXT:
{text}

Return JSON with:
- title
- entities
- summary
- keywords
"""