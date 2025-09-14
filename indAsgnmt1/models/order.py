from __future__ import annotations

from datetime import datetime
import itertools
from typing import List, Optional
from pydantic import BaseModel, Field
from .food import FoodBase

class OrderBase(BaseModel):
    customer_name: str = Field(..., description="Name of the customer")
    foods: List[FoodBase] = Field(
        default_factory=list,
        description="List of foods included in the order"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "customer_name": "Alice",
                "foods": [
                    {"name": "Pizza", "price": 12.5},
                    {"name": "Coke", "price": 2.5}
                ]
            }
        }
    }


class OrderCreate(OrderBase):
    """For creating new order (client provides customer_name and foods)."""
    model_config = {
        "json_schema_extra": {
            "example": {
                "customer_name": "Alice",
                "foods": [
                    {"name": "Pizza", "price": 12.5},
                    {"name": "Coke", "price": 2.5}
                ]
            }
        }
    }


class OrderUpdate(BaseModel):
    """Partial update for order."""
    customer_name: Optional[str] = Field(None, description="Updated customer name")
    foods: Optional[List[FoodBase]] = Field(
        None,
        description="Updated list of foods"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"customer_name": "Bob"},
                {"foods": [{"name": "Burger", "price": 8.0}]}
            ]
        }
    }


class OrderRead(OrderBase):
    id: int = Field(
        default_factory=itertools.count().__next__,
        description="Order ID"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Order creation timestamp"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 101,
                    "customer_name": "Alice",
                    "foods": [
                        {"name": "Pizza", "price": 12.5},
                        {"name": "Coke", "price": 2.5}
                    ],
                    "created_at": "2025-09-13T12:00:00Z"
                }
            ]
        }
    }
