from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PaymentBase(BaseModel):
    invoice_id: int
    amount: float
    notes: Optional[str] = None
    payment_method_id: Optional[int] = None
    additional_fields: Optional[dict] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentRead(PaymentBase):
    id: int
    created_at: Optional[datetime] = None
    supplier_currency_account_id: int
    payment_method: Optional[str] = None
    file: Optional[str] = None

    class Config:
        from_attributes = True
