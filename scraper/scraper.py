import requests

from scraper.config import (
    BASE_URL,
    CATEGORIES,
    HEADERS,
    MAX_RETRIES,
    REQUEST_TIMEOUT,
    SCRAPER_DELAY,
    PAGES_PER_CATEGORY
)

from scraper.parser import parse_products

from scraper.utils import (
    log_info,
    log_error,
    save_raw_data,
    delay
)


def fetch_page(url, params):

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            response = requests.get(
                url,
                headers=HEADERS,
                params=params,
                timeout=REQUEST_TIMEOUT
            )

            response.raise_for_status()

            return response.text

        except requests.RequestException as error:

            log_error(
                f"Attempt {attempt} failed: {error}"
            )

            delay(2)

    return None


def scrape_category(category):

    all_products = []

    url = f"{BASE_URL}/{category}"

    log_info(f"Scraping category: {category}")

    html = fetch_page(url, {})

    if not html:
        return []

    products = parse_products(html, category)

    log_info(
        f"Extracted {len(products)} products"
    )

    all_products.extend(products)

    save_raw_data(
        all_products,
        category.replace("/", "_")
    )

    delay(SCRAPER_DELAY)

    return all_products

def run_scraper():

    final_data = []

    for category in CATEGORIES:

        category_products = scrape_category(category)

        final_data.extend(category_products)

    log_info(
        f"Total products scraped: {len(final_data)}"
    )

    return final_data


def main():

    total_products = []

    for category in CATEGORIES:

        products = scrape_category(category)

        total_products.extend(products)

    log_info(
        f"Total products scraped: "
        f"{len(total_products)}"
    )

    return total_products


if __name__ == "__main__":

    main()