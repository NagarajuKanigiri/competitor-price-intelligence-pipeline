from pydantic import BaseModel
from datetime import datetime


class ProductResponse(BaseModel):

    id: int

    product_name: str

    brand: str

    category: str

    current_price: float | None

    original_price: float | None

    discount_percentage: float | None

    rating: float | None

    review_count: int | None

    availability: bool

    product_url: str

    scraped_at: datetime

    class Config:

        from_attributes = True