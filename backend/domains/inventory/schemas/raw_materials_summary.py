from pydantic import BaseModel
from typing import Optional
from domains.supplier.schemas.supplier import SupplierResponse

class RawMaterialsSummaryBase(BaseModel):
    category: str
    supplier_name: Optional[str] = None
    degree: str
    paper_type: str
    roll_width: float
    gsm: float
    quantity: int
    weight: Optional[float] = None
    supp_id:Optional[int] = None
    


class RawMaterialsSummaryCreate(RawMaterialsSummaryBase):
    pass


class RawMaterialsSummaryUpdate(BaseModel):
    category: Optional[str] = None
    supplier_name: Optional[str] = None
    degree: Optional[str] = None
    paper_type: Optional[str] = None
    roll_width: Optional[float] = None
    gsm: Optional[float] = None
    quantity: Optional[int] = None
    weight: Optional[float] = None


class RawMaterialsSummaryResponse(BaseModel):
    id: int
    category: str
    supplier_name: Optional[str] = None
    degree: str
    paper_type: str
    roll_width: float
    gsm: float
    quantity: int
    weight: Optional[float] = None
    supp_id: Optional[int] = None  
    supplier: Optional[SupplierResponse] = None  


    class Config:
        from_attributes = True
