import asyncio
import aiohttp
import random


class AsyncCrawler:

    def __init__(self, urls, concurrency=20, retries=3):
        self.urls = urls
        self.concurrency = concurrency
        self.retries = retries
        self.semaphore = asyncio.Semaphore(concurrency)

    async def fetch(self, session, url):

        async with self.semaphore:

            for attempt in range(self.retries):

                try:
                    headers = {
                        "User-Agent": "Mozilla/5.0"
                    }

                    async with session.get(url, headers=headers, timeout=20) as response:

                        html = await response.text()

                        # SUCCESS RESPONSE (ALWAYS SAME STRUCTURE)
                        return {
                            "url": url,
                            "status": response.status,
                            "html": html[:2000]
                        }

                except Exception:
                    wait = 2 ** attempt + random.random()
                    await asyncio.sleep(wait)

            # FINAL FAILURE RESPONSE
            return {
                "url": url,
                "status": "failed",
                "html": None
            }

    async def run(self):

        async with aiohttp.ClientSession() as session:

            tasks = [self.fetch(session, url) for url in self.urls]

            results = await asyncio.gather(*tasks)

            return results