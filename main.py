
from fastapi import FastAPI, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

products = []


class Product(BaseModel):
    name: str
    price: int = Field(gt=0)


@app.post("/add_product")
def add_product(product: Product):
    products.append(product)
    return {"message": "qoshildi",}


@app.get("/get_products")
def get_products():
    return products


@app.get("/products/filter")
def filter_products(
    min_price: Optional[int] = Query(None),
    max_price: Optional[int] = Query(None)
):
    result = products

    if min_price is not None:
        result = [p for p in result if p.price >= min_price]

    if max_price is not None:
        result = [p for p in result if p.price <= max_price]

    return result
