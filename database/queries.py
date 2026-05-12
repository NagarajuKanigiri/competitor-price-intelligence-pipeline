from sqlalchemy.orm import Session

from database.models import Product


def product_exists(
    db: Session,
    product_url: str
):

    return db.query(Product).filter(
        Product.product_url == product_url
    ).first()


def insert_product(
    db: Session,
    product_data: dict
):

    existing_product = product_exists(
        db,
        product_data["product_url"]
    )

    if existing_product:

        # Update existing product

        existing_product.current_price = (
            product_data["current_price"]
        )

        existing_product.original_price = (
            product_data["original_price"]
        )

        existing_product.discount_percentage = (
            product_data["discount_percentage"]
        )

        existing_product.rating = (
            product_data["rating"]
        )

        existing_product.review_count = (
            product_data["review_count"]
        )

        existing_product.scraped_at = (
            product_data["scraped_at"]
        )

        db.commit()

        return "updated"

    # Insert new product

    product = Product(**product_data)

    db.add(product)

    db.commit()

    return "inserted"