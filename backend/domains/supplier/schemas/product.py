from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime

class ProductBase(BaseModel):
    material_type: str
    category: Optional[str] = None
    degree: str
    gsm: Optional[float] = None
    roll_width_cm: Optional[float] = None
    base_unit: Optional[str] = "TON"

    @validator("material_type", "category", "degree", "base_unit", pre=True)
    def strip_whitespace(cls, v):
        if isinstance(v, str):
            return v.strip()
        return v

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    sku_code: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True