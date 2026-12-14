
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Inventory Management API",
    description="Inventory Management API using FastAPI",
    version="1.0.0"
)


class ProductCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category: str = Field(min_length=3, max_length=30)


products = {}

product_id_counter = 1


@app.get("/")
def home():
    return {
        "message": "Welcome to Inventory Management API"
    }


@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    global product_id_counter

    for existing_product in products.values():
        if existing_product["name"].lower() == product.name.lower():
            raise HTTPException(
                status_code=400,
                detail="Product already exists"
            )

    new_product = {
        "id": product_id_counter,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity,
        "category": product.category
    }

    products[product_id_counter] = new_product
    product_id_counter += 1

    return {
        "message": "Product created successfully",
        "product": new_product
    }


@app.get("/products")
def get_all_products():
    return {
        "total_products": len(products),
        "products": list(products.values())
    }


@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return products[product_id]


@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductCreate):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for existing_id, existing_product in products.items():
        if existing_id != product_id and existing_product["name"].lower() == product.name.lower():
            raise HTTPException(
                status_code=400,
                detail="Another product with this name already exists"
            )

    updated_product = {
        "id": product_id,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity,
        "category": product.category
    }

    products[product_id] = updated_product

    return {
        "message": "Product updated successfully",
        "product": updated_product
    }


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    deleted_product = products.pop(product_id)

    return {
        "message": "Product deleted successfully",
        "deleted_product": deleted_product
    }
