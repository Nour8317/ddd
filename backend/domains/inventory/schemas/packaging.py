from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional, Union
from typing import Literal



class PackagingBase(BaseModel):
    material_name: Optional[str]= None
    material_type: Optional[str]= None
    weight: float = Field(..., ge=0)
    dimensions: Optional[str]= None
    quantity: int = Field(..., ge=0)

    supplier_currency_account_id: Optional[int] = None
    po_id: Optional[int] = None


class PackagingCreate(PackagingBase):
    pass

class PackagingOut(PackagingBase):
    id: int
    supplier_name: Optional[str] = None
    supplier_id: Optional[int] = None

    class Config:
        from_attributes = True
