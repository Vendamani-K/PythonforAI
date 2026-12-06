from pydantic import BaseModel, Field
from typing import Literal


class ProductRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Text containing product information"
    )


class ProductResponse(BaseModel):
    product: str
    price: float = Field(gt=0)
    category: Literal[
        "Electronics",
        "Furniture",
        "Clothing",
        "Books",
        "Sports"
    ]