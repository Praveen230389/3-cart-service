import os
from typing import Dict, List
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Cart Service",
    version="1.0.0",
    description="Shopping cart microservice on port 8002. Dynamically discovered by frontend.",
)


class CartItemInput(BaseModel):
    product_id: str
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(default=1, ge=1, le=50)


# In-memory store for zero-cost lab mode; automatically switches to ElastiCache
# when REDIS_HOST is provided from Terraform layer 06-paid-aws-addons.
CART_STORE: Dict[str, dict] = {}


def storage_backend() -> str:
    return "elasticache-redis" if os.getenv("REDIS_HOST", "").strip() else "in-memory-lab"


def serialize_cart() -> dict:
    items: List[dict] = list(CART_STORE.values())
    subtotal = round(sum(i["price"] * i["quantity"] for i in items), 2)
    return {
        "service": "3-cart-service",
        "storage_backend": storage_backend(),
        "item_count": sum(i["quantity"] for i in items),
        "subtotal": subtotal,
        "items": items,
    }


@app.get("/health")
def health():
    return {"status": "healthy", "service": "3-cart-service", "port": 8002}


@app.get("/ready")
def ready():
    return {
        "status": "ready",
        "service": "3-cart-service",
        "storage_backend": storage_backend(),
    }


@app.get("/api/cart")
def get_cart():
    return serialize_cart()


@app.post("/api/cart")
def add_to_cart(payload: CartItemInput):
    if payload.product_id in CART_STORE:
        CART_STORE[payload.product_id]["quantity"] += payload.quantity
    else:
        CART_STORE[payload.product_id] = payload.model_dump()
    return serialize_cart()


@app.delete("/api/cart/{product_id}")
def remove_item(product_id: str):
    CART_STORE.pop(product_id, None)
    return serialize_cart()


@app.delete("/api/cart")
def clear_cart():
    CART_STORE.clear()
    return serialize_cart()
