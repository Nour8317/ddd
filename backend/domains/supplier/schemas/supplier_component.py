from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional
from domains.supplier.schemas.component import ComponentRead

class SupplierComponentBase(BaseModel):
    supp_currency_account_id: int
    component_id: int
    price: Optional[float] = None
    unit: Optional[str] = None



class SupplierComponentCreate(SupplierComponentBase):
    pass


class SupplierComponentRead(SupplierComponentBase):
    id: int
    supplier_id: int
    currency: Optional[str] = None
    supplier_sku_code: Optional[str] = None
    last_price_updated_by: Optional[int] = None
    last_price_updated_at: Optional[datetime] = None
    # compoenent: Optional[ComponentRead] = None
    component: ComponentRead
    class Config:
        orm_mode = True