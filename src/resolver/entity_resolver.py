class EntityResolver:


    def __init__(self):

        self.mapping = {

            "open ai":"OpenAI",

            "openai inc":"OpenAI",

            "openai":"OpenAI",

            "google deepmind":"DeepMind",

            "deepmind":"DeepMind",

            "anthropic ai":"Anthropic",

            "anthropic":"Anthropic"

        }



    def normalize(self, name):


        key = name.lower().strip()


        return self.mapping.get(
            key,
            name
        )




if __name__=="__main__":


    resolver = EntityResolver()


    tests=[

        "Open AI",

        "OpenAI Inc",

        "deepmind",

        "Anthropic AI"

    ]


    for t in tests:

        print(
            t,
            "->",
            resolver.normalize(t)
        )