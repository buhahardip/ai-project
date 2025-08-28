import random, time
from typing import Dict, Any
from tenacity import retry, stop_after_attempt, wait_random_exponential
from common.utils import jitter_delay, redact

HEADERS_POOL = [
    {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/123 Safari/537.36"},
    {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/15.1 Safari/605.1.15"},
]

class CrawlResult(dict):
    pass

class CrawlerAgent:
    def __init__(self, name="agent"):
        self.name = name

    @retry(stop=stop_after_attempt(3), wait=wait_random_exponential(multiplier=0.3, max=5))
    def fetch(self, url: str) -> CrawlResult:
        # DEMO: no real network calls; pretend to fetch and parse
        time.sleep(jitter_delay(0.1, 0.3))
        headers = random.choice(HEADERS_POOL)
        content = f"<html><title>Mock {redact(url)}</title></html>"
        # parse product (toy)
        return CrawlResult({
            "url": url,
            "title": f"Parsed Title for {url.split('/')[-1]}",
            "price": round(random.uniform(100, 1200), 2),
            "currency": "USD",
            "retailer": "MockRetailer",
            "headers_used": headers,
        })
