from bs4 import BeautifulSoup
from datetime import datetime


def safe_extract_text(element):

    return element.get_text(strip=True) if element else None


def extract_price(price_text):

    if not price_text:
        return None

    cleaned = (
        price_text.replace("$", "")
        .replace("₹", "")
        .replace(",", "")
        .strip()
    )

    try:
        return float(cleaned)
    except ValueError:
        return None


def parse_products(html, category):

    soup = BeautifulSoup(html, "html.parser")

    product_cards = soup.find_all("div", class_="thumbnail")

    products = []

    for card in product_cards:

        try:

            name = safe_extract_text(
                card.find("a", class_="title")
            )

            current_price = extract_price(
                safe_extract_text(
                    card.find("h4", class_="price")
                )
            )

            original_price = None

            discount = None

            rating_element = card.find(
                "p",
                class_="review-count"
            )

            review_count = (
                rating_element.get_text(strip=True)
                if rating_element
                else None
            )

            rating = len(
                card.find_all(
                    "span",
                    class_="ws-icon-star"
                )
            )

            availability = True

            product_link = card.find(
                "a",
                class_="title"
            )

            product_url = (
                "https://webscraper.io" + product_link["href"]
                if product_link and product_link.get("href")
                else None
            )

            brand = (
                name.split()[0]
                if name
                else "Unknown"
            )

            product = {
                "product_name": name,
                "brand": brand,
                "category": category,
                "current_price": current_price,
                "original_price": original_price,
                "discount_percentage": discount,
                "rating": rating,
                "review_count": review_count,
                "availability": availability,
                "product_url": product_url,
                "scraped_at": datetime.utcnow().isoformat()
            }

            products.append(product)

        except Exception as error:
            print(f"Error parsing product: {error}")

    return products