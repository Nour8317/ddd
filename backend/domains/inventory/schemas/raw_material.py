from pydantic import BaseModel, Field
from typing import Optional, Union, List
from datetime import datetime
from typing import Literal
from domains.inventory.schemas.paper_roll import PaperRollOut
from domains.supplier.schemas.supplier import SupplierOut

class RawMaterialBase(BaseModel):
    category: str
    degree: str
    quantity: int = Field(..., ge=0)
    paper_type: str
    roll_width: float = Field(..., ge=0)
    gsm: float = Field(..., ge=0)
    job_order_id: int
    status: Optional[str] = "not priced"
    supp_currency_account_id: Optional[int]
    po_id: Optional[int] = None


class RawMaterialCreate(RawMaterialBase):
    category: str
    weights: Optional[List[float]] = None   

class RawMaterialOut(RawMaterialBase):
    id: int
    received_at: datetime
    serial_number: Optional[str] = None
    paper_rolls: List[PaperRollOut] = []
    summary_id: Optional[int] = None
    supp_currency_account_id: Optional[int] = None 
    supplier_id: Optional[int] = None 
    supplier : Optional[SupplierOut] = None
    class Config:
        from_attributes = True


class RawMaterialGeneralSummary(BaseModel):
    paper_type: str
    roll_width: float
    category: str
    degree: str
    gsm: float
    quantity: int

class Combination(BaseModel):
    gsm: Union[str, float, int]
    degree: str
    category: str
    quantity: float

class FilterSummaryOut(BaseModel):
    group_value: Union[str, float, int]
    combinations: List[Combination]
