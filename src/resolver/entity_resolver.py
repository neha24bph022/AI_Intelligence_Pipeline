import re


class EntityResolver:

    def __init__(self):

        # Canonical database (mock 50 AI companies subset)
        self.canonical_entities = {
            "openai": "OpenAI",
            "google": "Google",
            "meta": "Meta",
            "microsoft": "Microsoft",
            "deepmind": "DeepMind",
            "anthropic": "Anthropic",
            "nvidia": "Nvidia",
            "apple": "Apple",
            "amazon": "Amazon",
            "tesla": "Tesla"
        }

    # -----------------------------
    # CLEAN TEXT
    # -----------------------------
    def clean(self, text):
        return re.sub(r"[^a-zA-Z0-9 ]", "", text).lower().strip()

    # -----------------------------
    # FUZZY MATCH LOGIC (simple version)
    # -----------------------------
    def match_entity(self, text):

        cleaned = self.clean(text)

        # direct match
        for key in self.canonical_entities:

            if key in cleaned:
                return self.canonical_entities[key]

        # partial word matching
        words = cleaned.split()

        for word in words:
            if word in self.canonical_entities:
                return self.canonical_entities[word]

        return text.strip()

    # -----------------------------
    # NORMALIZE SINGLE ENTITY
    # -----------------------------
    def normalize(self, entity_name):

        if not entity_name:
            return None

        return self.match_entity(entity_name)

    # -----------------------------
    # NORMALIZE LIST OF ENTITIES
    # -----------------------------
    def normalize_batch(self, entities):

        if not entities:
            return []

        normalized = []

        for e in entities:
            norm = self.normalize(e)

            if norm not in normalized:
                normalized.append(norm)

        return normalized

    # -----------------------------
    # ENTITY MAPPING LOG (IMPORTANT FOR ASSIGNMENT)
    # -----------------------------
    def build_mapping_log(self, raw_entities):

        log = []

        for entity in raw_entities:

            canonical = self.normalize(entity)

            log.append({
                "raw": entity,
                "canonical": canonical
            })

        return log