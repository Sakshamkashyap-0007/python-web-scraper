import requests
import logging
import time
from scraper.config import BASE_URL, HEADERS

RETRY_LIMIT = 3
RETRY_DELAY = 2

logger = logging.getLogger("scraper.fetcher")


def fetch_page(url):
    """
    Fetch a web page with retry logic.
    Args:
        url (str): URL to fetch.
    Returns:
        str: HTML content.
    """
    for attempt in range(RETRY_LIMIT):
        try:
            logger.info(f"Fetching URL: {url} (Attempt {attempt+1})")
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            if attempt < RETRY_LIMIT - 1:
                logger.info("Retrying...")
                time.sleep(RETRY_DELAY)
            else:
                logger.error(f"Failed after {RETRY_LIMIT} attempts.")
                return None
