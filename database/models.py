from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    DateTime
)

from datetime import datetime

from database.db import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String,
        nullable=False
    )

    brand = Column(String)

    category = Column(String)

    current_price = Column(Float)

    original_price = Column(Float)

    discount_percentage = Column(Float)

    rating = Column(Float)

    review_count = Column(Integer)

    availability = Column(Boolean)

    product_url = Column(
        String,
        unique=True,
        nullable=False
    )

    scraped_at = Column(DateTime)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )