# main.py

# -----------------------------
# 1️⃣ Import Required Modules
# -----------------------------
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional

# -----------------------------
# 2️⃣ Initialize FastAPI App
# -----------------------------
app = FastAPI(title="Product Store API", version="1.0")

# -----------------------------
# 3️⃣ In-Memory Database
# -----------------------------
products_db = []  # This list will store all products

# -----------------------------
# 4️⃣ Pydantic Model for Product
# -----------------------------
class Product(BaseModel):
    id: int = Field(..., gt=0)  # ID must be greater than 0
    name: str = Field(..., min_length=3, max_length=50)
    price: float = Field(..., gt=0)
    description: Optional[str] = None
    in_stock: bool = True
    
# -----------------------------
# 5️⃣ POST Endpoint: Create Product
# -----------------------------
@app.post("/products/", response_model=Product, status_code=201)
def create_product(product: Product):
    # Check if product ID already exists
    for p in products_db:
        if p.id == product.id:
            raise HTTPException(status_code=400, detail="Product with this ID already exists")
    
    # Add product to database
    products_db.append(product)
    return product
    
# -----------------------------
# GET Endpoint: All Products
# -----------------------------
@app.get("/products/", response_model=List[Product])
def get_all_products():
    return products_db
# -----------------------------
# PUT Endpoint: Update Product
# -----------------------------
@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, updated_product: Product):
    for index, p in enumerate(products_db):
        if p.id == product_id:
            products_db[index] = updated_product  # Update the product
            return updated_product
    raise HTTPException(status_code=404, detail="Product not found")
# -----------------------------
# DELETE Endpoint: Remove Product
# -----------------------------
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, p in enumerate(products_db):
        if p.id == product_id:
            del products_db[index]  # Remove product
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")

