import logging
import argparse
import os

from scraper.fetcher import fetch_page
from scraper.parser import parse_listings
from scraper.cleaner import clean_data
from scraper.exporter import export_to_excel
from scraper.config import BASE_URL

LOG_PATH = os.path.join("logs", "scraper.log")
logging.basicConfig(
    filename=LOG_PATH,
    filemode="a",
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO
)
logger = logging.getLogger("scraper.main")


def scrape_all(base_url):
    logger.info("Scraping started.")
    html = fetch_page(base_url)

    if not html:
        logger.error(f"Failed to fetch page: {base_url}")
        return None

    records = parse_listings(html)
    logger.info(f"Scraped {len(records)} records")

    df = clean_data(records)
    logger.info(f"Total records after cleaning: {len(df)}")

    return df


def main():
    parser = argparse.ArgumentParser(description="Professional Web Scraper")
    parser.add_argument(
        "--url",
        type=str,
        default=BASE_URL,
        help=f"Base URL to scrape (default: {BASE_URL})"
    )
    parser.add_argument(
        "--timestamped",
        action="store_true",
        help="Save Excel with timestamped filename"
    )

    args = parser.parse_args()

    df = scrape_all(args.url)

    if df is None or df.empty:
        print("No data scraped.")
        return

    filepath = export_to_excel(
        df,
        output_dir="output",
        timestamped=args.timestamped
    )

    print(f"Scraping complete. Data saved to {filepath}")


if __name__ == "__main__":
    main()
