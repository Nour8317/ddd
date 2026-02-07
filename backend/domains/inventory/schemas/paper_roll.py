from pydantic import BaseModel, Field
from typing import Optional
from domains.supplier.schemas.supplier import SupplierOut

class PaperRollBase(BaseModel):
    raw_id: int
    roll_id: int
    paper_type: str
    gsm: float = Field(..., ge=0)
    roll_width: float = Field(..., ge=0)
    job_order_id: Optional[int] = None
    serial_number: str
    status: Optional[str] = "available"
    weight: Optional[float] = None
    cost: Optional[float] = None   
    currency: Optional[str] = None 
    category: Optional[str] = None
    degree: Optional[str] = None
    po_id: Optional[int] = None

class RollPriceRequest(BaseModel):
    cost: float
    currency: str



class PaperRollCreate(PaperRollBase):
    pass

class PaperRollOut(PaperRollBase):
    id: int
    summary_id: Optional[int] = None
    supplier : Optional[SupplierOut] = None
    class config:
        from_attributes = True
    