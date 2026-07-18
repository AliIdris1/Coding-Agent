from fastapi import FastAPI, HTTPException
from typing import List
from models import Product, ProductCreate, ProductUpdate

app = FastAPI()

products_db = []
next_id = 1

@app.post("/products/", response_model=Product)
async def create_product(product: ProductCreate):
    """Creates a new product."""
    global next_id
    new_product = Product(id=next_id, **product.model_dump())
    next_id += 1
    products_db.append(new_product)
    return new_product

@app.get("/products/", response_model=List[Product])
async def get_all_products():
    """Returns a list of all products."""
    return products_db

@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Returns a single product by its ID."""
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: int, updated_product_data: ProductUpdate):
    """Updates an existing product by its ID."""
    for idx, product in enumerate(products_db):
        if product.id == product_id:
            update_data = updated_product_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(product, key, value)
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}", response_model=dict)
async def delete_product(product_id: int):
    """Deletes a product by its ID."""
    for idx, product in enumerate(products_db):
        if product.id == product_id:
            del products_db[idx]
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")
