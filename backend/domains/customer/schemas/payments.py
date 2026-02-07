from pydantic import BaseModel
from typing import Optional

class PaymentCreate(BaseModel):
    invoice_number: int
    payment_amount: float
    payment_method_id: Optional[int] = None
    additional_fields: Optional[dict] = None
    notes: Optional[str] = None

class PaymentResponse(BaseModel):
    message: str
    invoice_number: str
    total_amount: float
    paid_amount: float
    remaining_amount: float
    additional_fields: Optional[dict] = None
    payment_method: Optional[str] = None
    status: str
    file: Optional[str] = None

    class Config:
        orm_mode = True