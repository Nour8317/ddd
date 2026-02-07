from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from domains.customer.schemas.currency_account import CurrencyAccountResponse
from domains.admin.schemas.payment_methods import PaymentMethodResponse


class ItemInvoiceBase(BaseModel):
    job_order_american_box_id: Optional[int] = None
    job_order_sheet_carton_id: Optional[int] = None
    job_order_rolls_id: Optional[int] = None
    payment_type: Optional[int] = None
    payment_terms: Optional[str] = None
    notes: Optional[str] = None

    currency_account_id: Optional[int] = None


class ItemInvoiceCreate(ItemInvoiceBase):
    pass


class ItemInvoiceUpdate(ItemInvoiceBase):
    pass


class ItemInvoiceResponse(ItemInvoiceBase):
    id: int
    invoice_number: str
    total_price: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    currency_account: Optional[CurrencyAccountResponse]
    payment_method: Optional[PaymentMethodResponse]
    class Config:
        orm_mode = True
