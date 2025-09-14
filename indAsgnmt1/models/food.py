from __future__ import annotations
from datetime import datetime
import itertools
from pydantic import BaseModel, Field
from typing import Optional


class FoodBase(BaseModel):
    
    name : str = Field(description="Food name")
    price : float = Field(description="price for the food")

    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Big Mac",
                "price": 7.99,
            }
        }
    }

class FoodCreate(FoodBase):
    """For creating new food (client provides name & price)."""
    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Big Mac",
                "price": 7.99,
            }
        }
    }


class FoodUpdate(BaseModel):
    """For updating existing food. Only price can be updated."""   
    price : Optional[float] = Field(description="price for the food must be positive")

    model_config = {
        "json_schema_extra": {
            "example": [
                {"price":6.99} 
            ]
        }
    }
class FoodRead(FoodBase):
    """Server returns full food info including ID & timestamps."""
    id: int = Field(default_factory=itertools.count().__next__, description="Food ID")
    
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "name": "Big Mac",
                    "price": 7.99,
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }