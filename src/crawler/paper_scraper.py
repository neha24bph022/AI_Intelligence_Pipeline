import aiohttp
import asyncio
from bs4 import BeautifulSoup
import ssl
import certifi
import json
from datetime import datetime


class PaperScraper:

    def __init__(self):
        self.url = "https://export.arxiv.org/api/query"


    async def fetch_papers(self, max_results=100):

        params = {
            "search_query": "cat:cs.AI",
            "start": 0,
            "max_results": max_results
        }


        ssl_context = ssl.create_default_context(
            cafile=certifi.where()
        )

        connector = aiohttp.TCPConnector(
            ssl=ssl_context
        )


        async with aiohttp.ClientSession(
            connector=connector
        ) as session:


            async with session.get(
                self.url,
                params=params
            ) as response:

                data = await response.text()

                return self.parse_response(data)



    def parse_response(self, xml_data):

        soup = BeautifulSoup(
            xml_data,
            "xml"
        )


        papers = []


        for entry in soup.find_all("entry"):


            paper = {

                "schemaVersion": "1.0",

                "recordType": "RESEARCH_PAPER",

                "content": {

                    "title":
                    entry.title.text.strip(),

                    "authors":
                    [
                        a.text.strip()
                        for a in entry.find_all("name")
                    ],

                    "paper_url":
                    entry.id.text.strip(),

                    "github_url":
                    None,

                    "github_stars":
                    0,

                    "published_date":
                    entry.published.text.strip()
                },


                "collectedAt":
                datetime.utcnow().isoformat()

            }


            papers.append(paper)


        return papers




async def main():


    scraper = PaperScraper()


    papers = await scraper.fetch_papers(100)


    with open(
        "output/research_papers.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            papers,
            f,
            indent=4,
            ensure_ascii=False
        )


    print(
        f"Saved {len(papers)} research papers"
    )




if __name__ == "__main__":

    asyncio.run(main())