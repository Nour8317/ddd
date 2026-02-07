from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SupplierCurrencyAccountBase(BaseModel):
    currency: str
    account_ref: Optional[str] = None

class SupplierCurrencyAccountCreate(SupplierCurrencyAccountBase):
    supplier_id: int

class SupplierCurrencyAccountUpdate(BaseModel):
    currency: Optional[str] = None
    account_ref: Optional[str] = None
    
    class Config:
        from_attributes = True

class SupplierCurrencyAccountResponse(SupplierCurrencyAccountBase):
    id: int
    supplier_id: int
    total_outstanding_balance : Optional[float]
    total_invoice_amount : Optional[float]
    total_amount_paid : Optional[float]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
