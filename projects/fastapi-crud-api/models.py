from typing import List, Optional
from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    name: Optional[str] = None
    price: Optional[float] = None
    

class Product(ProductBase):
    """
    Represents a product with a name, description, and price.
    The id is optional for creation but will be present for retrieved products.
    """
    id: int

    class Config:
        from_attributes = True
