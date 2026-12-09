from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):
    product_name: str
    brand: Optional[str] = None
    model_number: Optional[str] = None
    category: Optional[str] = None
    purchase_date: Optional[date] = None
    warranty_expiry: Optional[date] = None


class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    brand: Optional[str] = None
    model_number: Optional[str] = None
    category: Optional[str] = None
    purchase_date: Optional[date] = None
    warranty_expiry: Optional[date] = None


class ProductResponse(ProductCreate):
    product_id: int
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)