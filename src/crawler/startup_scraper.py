import json
from datetime import datetime


class StartupScraper:


    def collect(self):

        startups = []


        sample_data = [
            ("OpenAI", "AI Research Company"),
            ("Anthropic", "AI Safety Company"),
            ("DeepMind", "AI Research Lab"),
            ("NVIDIA", "AI Hardware Company"),
            ("Mistral AI", "AI Model Company")
        ]


        for name, desc in sample_data:

            startups.append({

                "schemaVersion":"1.0",

                "recordType":"STARTUP",

                "source":{
                    "name":"startup_dataset",
                    "url":"https://example.com"
                },

                "content":{
                    "entityName":name,
                    "description":desc,
                    "employeeCount":None
                },

                "collectedAt":
                datetime.utcnow().isoformat()

            })


        return startups




if __name__=="__main__":

    data = StartupScraper().collect()


    with open(
        "../../output/startups.json",
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


    print(
        "Startup records saved:",
        len(data)
    )