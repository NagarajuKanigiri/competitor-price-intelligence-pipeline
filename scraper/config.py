BASE_URL = "https://webscraper.io/test-sites/e-commerce/allinone"

CATEGORIES = [
    "computers/laptops",
    "phones/touch"
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}

MAX_RETRIES = 3

REQUEST_TIMEOUT = 10

SCRAPER_DELAY = 2

PAGES_PER_CATEGORY = 3