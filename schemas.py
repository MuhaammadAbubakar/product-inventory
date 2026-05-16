from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ─── Request Schemas ──────────────────────────────────────────────────────────
class ProductCreate(BaseModel):
    name:        str   = Field(..., min_length=1, max_length=100, example="Laptop")
    description: Optional[str] = Field(None, example="High performance laptop")
    category:    str   = Field(..., example="Electronics")
    price:       float = Field(..., gt=0, example=75000.00)
    quantity:    int   = Field(..., ge=0, example=10)


class ProductUpdate(BaseModel):
    name:        Optional[str]   = Field(None, max_length=100)
    description: Optional[str]   = None
    category:    Optional[str]   = None
    price:       Optional[float] = Field(None, gt=0)
    quantity:    Optional[int]   = Field(None, ge=0)


# ─── Response Schema ──────────────────────────────────────────────────────────
class ProductResponse(BaseModel):
    id:          int
    name:        str
    description: Optional[str]
    category:    str
    price:       float
    quantity:    int
    created_at:  Optional[datetime]
    updated_at:  Optional[datetime]

    class Config:
        from_attributes = True
