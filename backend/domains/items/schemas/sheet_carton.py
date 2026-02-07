from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from domains.items.schemas.flut import FlutOut
from domains.items.schemas.order_steps import OrderStepCreate, OrderStepResponse


class CurrencyAccountOut(BaseModel):
    id: int
    accounting_id: Optional[int] = None
    currency: Optional[str] = None
    client_id: Optional[int] = None
    outstanding_balance: Optional[float] = None
    amount_paid: Optional[float] = None

    class Config:
        from_attributes = True

class SheetCartonBase(BaseModel):
    client_id: Optional[int] = None
    polygon_type: Optional[str] = None
    polygon_category: Optional[str] = None
    form_id: Optional[int] = None
    design: Optional[str] = None
    notes: Optional[str] = None
    sheet_length: Optional[float] = None
    sheet_width: Optional[float] = None
    total_weight: Optional[float] = None
    rolls_weight: Optional[float] = None
    waste_weight: Optional[float] = None
    expected_weight: Optional[float] = None
    ton_price: Optional[float] = None
    cost: Optional[float] = None
    gsm: Optional[float] = None
    currency: Optional[str] = None
    type: Optional[str] = None
    accounting_currency_account_id: Optional[int] = None
    currency_account: Optional[CurrencyAccountOut] = None  

class FlutCreate(BaseModel):
    layer_number: int
    paper_type: str
    supplier: Optional[str] = None
    weight: Optional[float] = None

class SheetCartonCreate(SheetCartonBase):
    flutes: List[FlutCreate] = []
    steps: Optional[List[OrderStepCreate]] = [] 
    item_name: Optional[str] = None
    
class SheetCartonOut(SheetCartonBase):
    id: int
    flutes: List[FlutOut] = []
    order_steps: List[OrderStepResponse] = []
    item_name: Optional[str] = None
    class Config:
        from_attributes = True  


class SheetCartonOutWithSerialNumber(SheetCartonOut):
    serial_number: Optional[str] = None

    


    
