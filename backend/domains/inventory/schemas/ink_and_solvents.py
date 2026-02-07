from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional, Union
from typing import Literal

class InksandSolventsBase(BaseModel):
    material_name: Optional[str] = None
    material_type: Optional[str] = None
    color: Optional[str] = None
    weight: Optional[float] = 0.0
    quantity: Optional[int] = 0
    color_code: Optional[str] = None
    po_id: Optional[int] = None
    received_at: Optional[datetime]

    supplier_currency_account_id: Optional[int] = None

class InksandSolventsCreate(InksandSolventsBase):
    pass

class InksandSolventsOut(InksandSolventsBase):
    id: int
    supplier_id: Optional[int] = None
    supplier_name: Optional[str] = None
    class Config:
        from_attributes = True