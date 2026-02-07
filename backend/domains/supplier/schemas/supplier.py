from enum import Enum
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from domains.supplier.schemas.supplier_currency_account import SupplierCurrencyAccountResponse

class SupplierType(str, Enum):
    paper_roll = "Paper Rolls"
    Component = "Components"
    Tapes = "Tapes"


class SupplierBase(BaseModel):
    supplier_name: str
    contact_name: Optional[str] = None
    contact_email: Optional[str] = None
    type: SupplierType  
    phone: Optional[str] = None
    address: Optional[str] = None
    tax_id: Optional[str] = None
class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    supplier_name: Optional[str] = None
    contact_name: Optional[str] = None
    contact_email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    tax_id: Optional[str] = None
    
    class Config:
        from_attributes = True

class SupplierResponse(SupplierBase):
    id: int
    code: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    supplier_currency_accounts: List[SupplierCurrencyAccountResponse] = []
    type: Optional[str]=None
    
    class Config:
        from_attributes = True




class SupplierOut(SupplierBase):
    id: int
    code: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    type: Optional[str]=None
    
    class Config:
        from_attributes = True
