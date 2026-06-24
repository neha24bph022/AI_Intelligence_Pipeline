import json
from datetime import datetime


class ProductScraper:


    def collect(self):

        products = []


        data = [
            ("ChatGPT","OpenAI","FREEMIUM"),
            ("Claude","Anthropic","FREEMIUM"),
            ("Gemini","Google","FREE"),
            ("Copilot","Microsoft","PAID"),
            ("Midjourney","Midjourney","PAID")
        ]


        for product, startup, price in data:


            products.append({

                "schemaVersion":"1.0",

                "recordType":"PRODUCT",

                "source":{
                    "name":"product_dataset",
                    "url":"https://example.com"
                },


                "content":{

                    "productName":product,

                    "startupName":startup,

                    "pricingModel":price

                },


                "collectedAt":
                datetime.now().isoformat()

            })


        return products




if __name__=="__main__":


    data = ProductScraper().collect()


    with open(
        "../../output/products.json",
        "w"
    ) as f:


        json.dump(
            data,
            f,
            indent=4
        )


    print(
        "Product records saved:",
        len(data)
    )