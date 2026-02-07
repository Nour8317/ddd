from pydantic import BaseModel
from typing import Optional

class FinalItemInvoiceBase(BaseModel):
    tax_percentage: Optional[float] = None
    discount_percentage: Optional[float] = None


class FinalItemInvoiceCreate(FinalItemInvoiceBase):
    additional_attributes:Optional[dict] = None
    item_serial_number: str


class FinalItemInvoiceResponse(FinalItemInvoiceBase):
    id: int
    invoice_number: str
    total_amount: float
    item_name: Optional[str] = None
    additional_attributes: Optional[dict] = None
    unit_price: float
    final_quantity: int
    user_id:int
    status: str
    file: Optional[str] = None

    class Config:
        orm_mode = True

class FinalItemInvoiceUpdate(BaseModel):
    tax_percentage: Optional[float] = None
    discount_percentage: Optional[float] = None
    notes: Optional[str] = None

