from src.crawler.paper_scraper import PaperScraper
from src.crawler.startup_scraper import StartupScraper
from src.crawler.product_scraper import ProductScraper
from src.resolver.entity_resolver import EntityResolver
from src.llm.extractor import LLMExtractor

import asyncio



async def run_pipeline():

    print("\nAI Intelligence Pipeline Started")
    print("-"*40)


    paper_scraper = PaperScraper()

    papers = await paper_scraper.fetch_papers(10)

    print(
        "Research Papers:",
        len(papers)
    )


    startups = StartupScraper().collect()

    print(
        "Startups:",
        len(startups)
    )


    products = ProductScraper().collect()

    print(
        "Products:",
        len(products)
    )


    resolver = EntityResolver()

    print(
        "Entity Example:",
        resolver.normalize("Open AI")
    )


    extractor = LLMExtractor()

    print(
        extractor.extract_entities(
            "OpenAI created ChatGPT using AI"
        )
    )


    print("-"*40)

    print(
        "Pipeline Completed Successfully"
    )




if __name__=="__main__":

    asyncio.run(run_pipeline())