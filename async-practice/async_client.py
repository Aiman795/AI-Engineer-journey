import asyncio
import logging

import httpx

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


class FetchError(Exception):
    """Raised when an API request fails."""


async def fetch_json(client: httpx.AsyncClient, url: str, params: dict | None = None) -> dict:
    try:
        r = await client.get(url, params=params)
        r.raise_for_status()
        logging.info("GET %s -> %s", r.url, r.status_code)
        return r.json()
    except httpx.TimeoutException as e:
        logging.error("Timed out fetching %s", url)
        raise FetchError(f"Timed out fetching {url}") from e
    except httpx.HTTPStatusError as e:
        code = e.response.status_code
        logging.error("HTTP %s for %s", code, url)
        raise FetchError(f"HTTP {code} for {url}") from e
    except ValueError as e:
        logging.error(e)
        raise FetchError(f"Invalid JSON from {url}") from e
    except httpx.RequestError as e:
        logging.error(e)
        raise FetchError(f"Could not reach {url}")

async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",   # good
        "https://httpbin.org/status/404",                 # HTTP error
        "https://httpbin.org/delay/5",                    # will time out
        "https://jsonplaceholder.typicode.com/posts/2",   # good
    ]
    async with httpx.AsyncClient(timeout=2) as client:
        results = await asyncio.gather(
            *[fetch_json(client, u) for u in urls], return_exceptions=True
        )

    for url, result in zip(urls, results):
        if isinstance(result, Exception):
            print("FAILED", url, "->", type(result).__name__, result)
        else:
            print("OK    ", url)

asyncio.run(main())