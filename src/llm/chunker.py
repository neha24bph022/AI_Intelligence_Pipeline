class TextChunker:

    def __init__(self, max_length=2000):
        self.max_length = max_length

    def chunk(self, text):

        if not text:
            return []

        return [
            text[i:i+self.max_length]
            for i in range(0, len(text), self.max_length)
        ]