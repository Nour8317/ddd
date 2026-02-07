from pydantic import BaseModel, Field
from typing import Optional

class StitchingMaterialBase(BaseModel):
    material_name: Optional[str]= None
    material_type: Optional[str]= None
    weight: float= Field(..., ge=0)
    quantity: int= Field(..., ge=0)
    supplier_currency_account_id: Optional[int] = None
    po_id: Optional[int] = None

class StitchingMaterialCreate(StitchingMaterialBase):
    pass

class StitchingMaterialOut(StitchingMaterialBase):
    id: int
    supplier_id: Optional[int] = None
    supplier_name: Optional[str] = None

    class Config:
        from_attributes = True
