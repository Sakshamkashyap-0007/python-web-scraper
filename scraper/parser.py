from bs4 import BeautifulSoup
from scraper.config import SELECTORS, BASE_URL
import logging

logger = logging.getLogger("scraper.parser")


def parse_listings(html):
    """
    Parse job listings from HTML.
    Returns a list of structured job records.
    """
    soup = BeautifulSoup(html, "html.parser")
    results = []

    listings = soup.select(SELECTORS["listing"])
    logger.info(f"Found {len(listings)} listings")

    for item in listings:
        title_el = item.select_one(SELECTORS["title"])
        company_el = item.select_one(SELECTORS["company"])
        location_el = item.select_one(SELECTORS["location"])
        url_el = item.select_one(SELECTORS["url"])

        record = {
            "title": title_el.get_text(strip=True) if title_el else None,
            "company": company_el.get_text(strip=True) if company_el else None,
            "location": location_el.get_text(strip=True) if location_el else None,
            "apply_url": (
                BASE_URL.rstrip("/") + url_el["href"]
                if url_el and url_el.has_attr("href")
                else None
            ),
        }

        results.append(record)

    return results

def get_next_page_url(html):
    return None
