from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class ComponentInvoiceBase(BaseModel):
    component_purchase_order_id: Optional[int] = None
    amount: float



class ComponentInvoiceCreate(ComponentInvoiceBase):
    pass


class ComponentInvoiceRead(ComponentInvoiceBase):
    id: int
    invoice_number: Optional[str] = None    
    supplier_id: Optional[int] = None
    component_id: Optional[int] = None
    currency: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    supp_currency_account_id: Optional[int] = None
    outstanding_balance: Optional[float] = None
    file: Optional[str] = None
    class Config:
        orm_mode = True
