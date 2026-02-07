from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from domains.items.schemas.american_box import AmericanBoxOutWithSerialNumber
from domains.items.schemas.sheet_carton import SheetCartonOutWithSerialNumber
from domains.items.schemas.rolls import RollOutWithSerialNumber

class AccountingNested(BaseModel):
    id: int
    tax_code: Optional[str]
    billing_address: Optional[str]
    shipping_address: Optional[str]
    
    created_at: Optional[datetime]

    class Config:
        orm_mode = True


class CurrencyAccountBase(BaseModel):
    currency: Optional[str]


class CurrencyAccountCreate(CurrencyAccountBase):
    accounting_id: int
    currency: str


class CurrencyAccountUpdate(CurrencyAccountBase):
    pass


class CurrencyAccountResponse(CurrencyAccountBase):
    id: int
    accounting_id: Optional[int]
    outstanding_balance: Optional[float]
    amount_paid: Optional[float]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    accounting: Optional[AccountingNested]  

    class Config:
        orm_mode = True


class CurrencyAccountOut(CurrencyAccountBase):
    id: int
    accounting_id: Optional[int]
    outstanding_balance: Optional[float]
    amount_paid: Optional[float]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True


class CurrencyAccountOrdersOut(CurrencyAccountBase):
    american_boxes: Optional[list[AmericanBoxOutWithSerialNumber]] = []
    sheet_cartons: Optional[list[SheetCartonOutWithSerialNumber]] = []
    rolls: Optional[list[RollOutWithSerialNumber]] = []