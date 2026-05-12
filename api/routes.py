from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from database.db import get_db
from database.models import Product

from api.schemas import ProductResponse


router = APIRouter()


@router.get("/products",
            response_model=list[ProductResponse])
def get_products(
    limit: int = 20,
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .limit(limit)
        .all()
    )

    return products


@router.get("/products/{product_id}",
            response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    return product


@router.get("/search",
            response_model=list[ProductResponse])
def search_products(
    q: str = Query(...),
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .filter(
            Product.product_name.ilike(f"%{q}%")
        )
        .all()
    )

    return products


@router.get("/top-discounts")
def get_top_discounts(
    limit: int = 5,
    db: Session = Depends(get_db)
):

    products = (
        db.query(Product)
        .filter(
            Product.discount_percentage.isnot(None)
        )
        .all()
    )

    cleaned_products = []

    for product in products:

        try:

            discount_value = float(
                str(product.discount_percentage)
                .replace("%", "")
                .replace("off", "")
                .strip()
            )

            cleaned_products.append(
                {
                    "product_name": product.product_name,
                    "brand": product.brand,
                    "discount_percentage": discount_value,
                    "current_price": product.current_price,
                    "original_price": product.original_price
                }
            )

        except:
            continue

    sorted_products = sorted(
        cleaned_products,
        key=lambda x: x["discount_percentage"],
        reverse=True
    )

    return sorted_products[:limit]


@router.get("/brand-analysis")
def brand_analysis(
    db: Session = Depends(get_db)
):

    results = (
        db.query(
            Product.brand,
            func.count(Product.id).label(
                "product_count"
            ),
            func.avg(
                Product.current_price
            ).label("average_price")
        )
        .group_by(Product.brand)
        .all()
    )

    analysis = []

    for row in results:

        analysis.append({
            "brand": row.brand,
            "product_count": row.product_count,
            "average_price": round(
                row.average_price,
                2
            )
            if row.average_price
            else None
        })

    return analysis


@router.get("/price-history")
def price_history(
    db: Session = Depends(get_db)
):

    products = (
        db.query(
            Product.product_name,
            Product.current_price,
            Product.scraped_at
        )
        .order_by(
            Product.scraped_at.desc()
        )
        .limit(20)
        .all()
    )

    return products