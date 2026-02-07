from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel
# from domains.supplier.schemas.invoice_file import InvoiceFileRead
# from domains.supplier.schemas.product import ProductResponse
# from domains.supplier.schemas.supplier_product import SupplierProductResponse
# from domains.supplier.schemas.goods_received_note import GoodsReceivedNoteResponse


class InvoiceBase(BaseModel):
    purchase_order_id: int
    invoice_date: date
    amount: float



class InvoiceCreate(BaseModel):
    purchase_order_id: int
    invoice_date: date
    amount: float



class InvoiceRead(InvoiceBase):
    id: int
    invoice_number: str
    supplier_id: int
    currency: str
    supp_currency_account_id: Optional[int] = None
    outstanding_balance: Optional[float] = None
    # files: Optional[List[InvoiceFileRead]] = None
    # product : Optional[ProductResponse] = None
    # supplier_product : Optional[SupplierProductResponse] = None
    # goods_received_notes : Optional[List[GoodsReceivedNoteResponse]] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
