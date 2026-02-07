from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional
from domains.supplier.schemas.component import ComponentRead
from domains.supplier.schemas.supplier_component import SupplierComponentRead

class ComponentPurchaseOrderBase(BaseModel):
    status: Optional[str] = None
    total_amount: Optional[float] = None
    supplier_component_id: Optional[int] = None
    description: Optional[str] = None
    unit: Optional[str] = None
    quantity: Optional[float] = None
    weight_in_tons: Optional[float] = None
    expected_delivery_date: Optional[date] = None
    po_type: Optional[str] = None


class ComponentPurchaseOrderCreate(ComponentPurchaseOrderBase):
    pass

class ComponentPurchaseOrderRead(ComponentPurchaseOrderBase):
    id: int
    po_number: Optional[str] = None
    supplier_id: Optional[int] = None
    supp_currency_account_id: Optional[int] = None
    component_id: Optional[int] = None
    currency: Optional[str] = None
    created_by: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    component: Optional[ComponentRead] = None
    supplier_component: Optional[SupplierComponentRead] = None 

    class Config:
        orm_mode = True
        from_attributes = True
