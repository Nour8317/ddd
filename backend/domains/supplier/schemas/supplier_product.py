from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal
from domains.supplier.schemas.product import ProductResponse

class SupplierProductBase(BaseModel):
    supplier_currency_account_id: int   
    supplier_sku_code: Optional[str] = None
    product_id: int
    ton_price: Decimal


class SupplierProductCreate(SupplierProductBase):
    pass

class SupplierProductUpdate(SupplierProductBase):
    reason: Optional[str] = None
    pass


class SupplierProductResponse(SupplierProductBase):
    id: int
    supplier_id: int
    supplier_sku_code: Optional[str] = None
    price_currency: str
    last_price_updated_by: Optional[int] = None
    last_price_updated_at: datetime
    product: ProductResponse
    class Config:
        from_attributes = True

