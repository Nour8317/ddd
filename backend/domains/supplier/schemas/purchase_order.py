from pydantic import BaseModel
from typing import Optional
from datetime import date
from domains.supplier.schemas.product import ProductResponse
from domains.supplier.schemas.supplier import SupplierOut

class PurchaseOrderBase(BaseModel):
    supplier_product_id: Optional[int] = None
    weight_in_tons: float
    description: Optional[str] = None
    quantity: Optional[float] = None
    expected_delivery_date: Optional[date] = None


class PurchaseOrderCreate(PurchaseOrderBase):
    pass




class PurchaseOrderRead(PurchaseOrderBase):
    id: int
    po_number: str
    total_amount: float
    supplier_currency_account_id: int
    supplier_id: int
    product_id: int
    unit: str
    currency: str
    status: Optional[str] = None
    product: ProductResponse   

    class Config:
        orm_mode = True


class PurchaseOrderSupplierRead(PurchaseOrderBase):
    id: int
    po_number: str
    total_amount: float
    supplier_currency_account_id: int
    supplier_id: int
    supplier: SupplierOut
    product_id: int
    unit: str
    currency: str
    status: Optional[str] = None
    product: ProductResponse   

    class Config:
        orm_mode = True


