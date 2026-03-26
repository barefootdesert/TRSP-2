from typing import Optional

from fastapi import FastAPI, HTTPException, Query


app = FastAPI(title="Task 3.2 - Products API")


sample_products = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99},
]


@app.get("/products/search")
def search_products(
    keyword: str = Query(..., min_length=1),
    category: Optional[str] = None,
    limit: int = Query(default=10, gt=0),
):
    results = []
    normalized_keyword = keyword.lower()
    for product in sample_products:
        if normalized_keyword in product["name"].lower():
            if category is None or product["category"].lower() == category.lower():
                results.append(product)
        if len(results) >= limit:
            break
    return results


@app.get("/product/{product_id}")
def get_product(product_id: int):
    for product in sample_products:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")
