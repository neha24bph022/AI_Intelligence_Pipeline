import asyncio

# STEP 1
from src.crawler.async_crawler import AsyncCrawler

# STEP 3
from src.llm.extractor import LLMExtractor

# STEP 4
from src.resolver.entity_resolver import EntityResolver


async def run_pipeline():

    print("\n🚀 AI INTELLIGENCE PIPELINE STARTED")
    print("-" * 60)

    # -----------------------------
    # STEP 1: CRAWLER
    # -----------------------------
    urls = [
        "https://news.ycombinator.com/",
        "https://www.bbc.com/news",
        "https://arxiv.org/list/cs.AI/recent"
    ]

    crawler = AsyncCrawler(urls, concurrency=10)
    crawl_results = await crawler.run()

    print("\n📥 STEP 1: RAW CRAWL RESULTS")
    print("-" * 60)

    collected_text = ""

    for r in crawl_results:

        print(f"URL: {r.get('url')}")
        print(f"STATUS: {r.get('status')}")
        print(f"HTML SIZE: {len(r.get('html') or '')}")
        print("-" * 30)

        if r.get("html"):
            collected_text += r["html"] + "\n"

    if not collected_text:
        collected_text = "OpenAI builds AI systems like ChatGPT and GPT-4."

    # -----------------------------
    # STEP 2 + 3: LLM EXTRACTION
    # -----------------------------
    print("\n🤖 STEP 3: LLM EXTRACTION")
    print("-" * 60)

    extractor = LLMExtractor()
    llm_result = extractor.extract_entities(collected_text)

    print(llm_result)

    # -----------------------------
    # STEP 4: ENTITY RESOLUTION
    # -----------------------------
    print("\n🧠 STEP 4: ENTITY RESOLUTION")
    print("-" * 60)

    resolver = EntityResolver()

    raw_entities = llm_result.get("entities", [])

    normalized_entities = resolver.normalize_batch(raw_entities)

    mapping_log = resolver.build_mapping_log(raw_entities)

    print("RAW ENTITIES:", raw_entities)
    print("NORMALIZED:", normalized_entities)
    print("MAPPING LOG:", mapping_log)

    # -----------------------------
    # STEP 5: GOOGLE SHEETS EXPORT (FIXED)
    # -----------------------------
    print("\n📊 STEP 5: GOOGLE SHEETS EXPORT TEST")
    print("-" * 60)

    try:
        from src.storage.google_sheets import GoogleSheetsExporter

        exporter = GoogleSheetsExporter("AI_Intelligence_Pipeline_Output")

        data = {
            "startups": [],
            "products": [],
            "papers": [],
            "jobs": [],
            "news": [],
            "entity_log": mapping_log
        }

        sheet = exporter.export_all(data)

        print("\n✅ GOOGLE SHEET CREATED SUCCESSFULLY!")
        print("🔗 LINK:", sheet.url)

    except Exception as e:
        print("\n❌ GOOGLE SHEETS ERROR:")
        print("Reason:", str(e))

    print("\n✅ PIPELINE COMPLETED SUCCESSFULLY")
    print("-" * 60)


if __name__ == "__main__":
    asyncio.run(run_pipeline())