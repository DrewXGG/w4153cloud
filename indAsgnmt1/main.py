from __future__ import annotations

import os
import socket
from datetime import datetime

from typing import Dict, List

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.food import FoodCreate, FoodUpdate, FoodRead
from models.order import OrderCreate, OrderUpdate, OrderRead 

port = int(os.environ.get("FASTAPIPORT", 8000))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
foods: Dict[int, FoodRead] = {}
orders: Dict[int, OrderRead] = {}

app = FastAPI(
    title="Order/Food API",
    description="Demo FastAPI app using Pydantic v2 models for Order and Food",
    version="0.1.0",
)

# -----------------------------------------------------------------------------
# Food endpoints
# -----------------------------------------------------------------------------
@app.get("/foods", response_model=List[FoodRead])
def list_foods():
    raise HTTPException(status_code=501, detail="Not implemented")

@app.post("/foods", response_model=FoodRead, status_code=201)
def create_food(food: FoodCreate):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.get("/foods/{food_id}", response_model=FoodRead)
def get_food(food_id: int):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.put("/foods/{food_id}", response_model=FoodRead)
def update_food(food_id: int, update: FoodUpdate):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.delete("/foods/{food_id}", status_code=204)
def delete_food(food_id: int):
    raise HTTPException(status_code=501, detail="Not implemented")




# -----------------------------------------------------------------------------
# Order endpoints
# -----------------------------------------------------------------------------

@app.get("/orders", response_model=List[OrderRead])
def list_orders():
    raise HTTPException(status_code=501, detail="Not implemented")

@app.post("/orders", response_model=OrderRead, status_code=201)
def create_order(order: OrderCreate):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.get("/orders/{order_id}", response_model=OrderRead)
def get_order(order_id: int):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.put("/orders/{order_id}", response_model=OrderRead)
def update_order(order_id: int, update: OrderUpdate):
    raise HTTPException(status_code=501, detail="Not implemented")

@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: int):
    raise HTTPException(status_code=501, detail="Not implemented")
# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Order/Food API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
