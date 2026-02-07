from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from domains.items.schemas.flut import FlutOut
from domains.items.schemas.order_steps import OrderStepCreate, OrderStepResponse, OrderStepUpdate


class CurrencyAccountOut(BaseModel):
    id: int
    accounting_id: Optional[int] = None
    currency: Optional[str] = None
    client_id: Optional[int] = None
    outstanding_balance: Optional[float] = None
    amount_paid: Optional[float] = None
    
    class Config:
        from_attributes = True

class RollsBase(BaseModel):
    client_id: Optional[int] = None
    roll_width: Optional[float] = None
    form_id: Optional[int] = None
    form_id: Optional[int] = None 
    notes: Optional[str] = None
    polygon_type: Optional[str] = None
    polygon_category: Optional[str] = None
    total_weight: Optional[float] = None
    waste_weight: Optional[float] = None
    expected_weight: Optional[float] = None
    ton_price: Optional[float] = None
    design: Optional[str] = None
    gsm: Optional[float] = None
    cost: Optional[float] = None
    currency: Optional[str] = None
    item_name: Optional[str] = None
    type: Optional[str] = None
    accounting_currency_account_id: Optional[int] = None 
    currency_account: Optional[CurrencyAccountOut] = None 

        
class RollsCreate(RollsBase):
    pass

class RollsOut(RollsBase):
    id: int
    created_at: datetime
    updated_at: datetime
    flutes: List[FlutOut] = []
    order_steps: List[OrderStepResponse] = []
    
    class Config:
        from_attributes = True  


class RollOutWithSerialNumber(RollsOut):
    serial_number: Optional[str] = None

class FlutCreate(BaseModel):
    layer_number: int
    paper_type: str
    supplier: Optional[str] = None
    weight: Optional[float] = None
    
class RollWithFlutesCreate(BaseModel):
    client_id: int
    item_name: str 
    roll_width: float
    form_id: Optional[int] = None 
    notes: Optional[str] = None
    polygon_type: Optional[str] = None
    polygon_category: Optional[str] = None
    cost: Optional[float] = None
    currency: Optional[str] = None
    accounting_currency_account_id: Optional[int] = None
    form_id: Optional[int] = None
    ton_price: Optional[float] = None
    expected_weight: Optional[float] = None
    flutes: List[FlutCreate] = [] 
    steps: Optional[List[OrderStepCreate]] = []

class RollWithFlutesUpdate(BaseModel):
    client_id: int
    item_name: str 
    roll_width: float
    form_id: Optional[int] = None 
    notes: Optional[str] = None
    polygon_type: Optional[str] = None
    polygon_category: Optional[str] = None
    cost: Optional[float] = None
    currency: Optional[str] = None
    accounting_currency_account_id: Optional[int] = None
    form_id: Optional[int] = None
    ton_price: Optional[float] = None
    expected_weight: Optional[float] = None
    steps: Optional[List[OrderStepUpdate]] = []
