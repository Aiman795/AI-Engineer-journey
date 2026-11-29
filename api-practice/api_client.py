import logging

import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class FetchError(Exception):
    """Raised when an API request fails."""


def fetch_json(url: str, params: dict | None = None, timeout: float = 5) -> dict:
    """GET a URL and return the parsed JSON. Raise FetchError on any failure."""
    try:
        r = requests.get(url, params=params, timeout=timeout)
        r.raise_for_status()            # turns 4xx / 5xx into HTTPError
        logging.info("GET %s -> %s", r.url, r.status_code)
        return r.json()                 # inside the try, so bad JSON is caught too
    except requests.exceptions.Timeout as e:
        logging.error("Timeout after %ss: %s", timeout, url)
        raise FetchError(f"The server took longer than {timeout}s to answer") from e
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code
        logging.error("HTTP %s for %s", status, url)
        raise FetchError(f"The server returned an error ({status})") from e
    except requests.exceptions.JSONDecodeError as e:
        logging.error("Response from %s was not valid JSON", url)
        raise FetchError("The server did not return valid JSON") from e
    except requests.exceptions.RequestException as e:
        logging.error("Request failed for %s: %s", url, e)
        raise FetchError("Could not reach the server") from e


if __name__ == "__main__":
    # 1. a call that should work
    weather = fetch_json(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": 33.68, "longitude": 73.05, "current": "temperature_2m"},
    )
    print(weather["current"])

    # 2. calls that should fail cleanly
    bad_calls = [
        ("https://httpbin.org/status/404", 5),                 # HTTP error
        ("https://httpbin.org/delay/5", 2),                    # timeout
        ("https://httpbin.org/html", 5),                       # 200 OK, but not JSON
        ("https://this-domain-does-not-exist-12345.com", 5),   # no such server
    ]
    for url, wait in bad_calls:
        try:
            fetch_json(url, timeout=wait)
        except FetchError as e:
            print("Caught:", e)