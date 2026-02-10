"""
Configuration for web scraper.
Edit selectors and URLs here for easy customization.
"""

BASE_URL = "https://realpython.github.io/fake-jobs/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
}
SELECTORS = {
    "listing": "div.card-content",
    "title": "h2.title",
    "company": "h3.company",
    "location": "p.location",
    "url": "a.card-footer-item"
}
PAGINATION_SELECTOR = ".pagination-next"
