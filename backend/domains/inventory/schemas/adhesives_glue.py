from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional, Union
from typing import Literal


class AdhesivesGlueBase(BaseModel):
    material_name: Optional[str]= None
    material_type: Optional[str]= None
    weight: float  = Field(..., ge=0)
    quantity: int = Field(..., ge=0)
    po_id: Optional[int] = None
    supplier_id: Optional[int] = None
    supplier_currency_account_id: Optional[int] = None

class AdhesivesGlueCreate(AdhesivesGlueBase):
    pass

class AdhesivesGlueOut(AdhesivesGlueBase):
    id: int
    supplier_name: Optional[str] = None
    class Config:
        from_attributes = True
