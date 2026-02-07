from pydantic import BaseModel
from typing import Any, Dict, Optional
from domains.customer.schemas.accounting import AccountingResponse
from domains.client.schemas.client import ClientOut


class PerformaInvoiceBase(BaseModel):
    item_name: str

    item_type: Optional[str] = None
    quantity: Optional[int] = None
    weight: Optional[float] = None
    payment_type: Optional[int] = None
    paymet_terms: Optional[str] = None
    notes: Optional[str] = None
    unit_price: Optional[float] = None
    currency_account_id: Optional[int] = None
    status: Optional[str] = None
    additional_attributes: Optional[Dict[str, Any]] = None


class PerformaInvoiceCreate(PerformaInvoiceBase):
    item_name: str
    quantity: int
    unit_price: float
    currency_account_id: int  


class PerformaInvoiceUpdate(PerformaInvoiceBase):
    pass


class PerformaInvoiceResponse(PerformaInvoiceBase):
    id: int
    total_price: Optional[float] = None
    accounting: Optional[AccountingResponse] = None  
    invoice_code: Optional[str] = None
    client_account: Optional[ClientOut] = None  

    class Config:
        orm_mode = True
