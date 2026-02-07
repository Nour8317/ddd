from pydantic import BaseModel, field_validator
from datetime import datetime, date
from typing import Optional

class ComponentPaymentBase(BaseModel):
    component_invoice_id: int
    amount: float



class ComponentPaymentCreate(ComponentPaymentBase):
    pass

class ComponentPaymentUpdate(BaseModel):
    amount: Optional[float] = None

    @field_validator("amount")
    def validate_amount(cls, v):
        if v is not None and v <= 0:
            raise ValueError("Payment amount must be greater than zero")
        return v

class ComponentPaymentRead(ComponentPaymentBase):
    id: int
    supplier_id: Optional[int] = None
    component_id: Optional[int] = None
    currency: Optional[str] = None
    supp_currency_account_id: Optional[int] = None
    file: Optional[str] = None
    created_at: Optional[datetime] = None
    class Config:
        orm_mode = True