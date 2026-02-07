from pydantic import BaseModel, root_validator, Field
from datetime import datetime
from typing import List, Optional, TYPE_CHECKING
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


class AmericanBoxBase(BaseModel):
    client_id: Optional[int] = None
    carton_length: Optional[float] = None
    carton_width: Optional[float] = None
    carton_height: Optional[float] = None
    tounge_dimension: Optional[float] = None
    gsm: Optional[float] = None
    glue_type: Optional[str] = None
    design: Optional[str] = None
    form_id: Optional[int] = None  
    polygon_type: Optional[str] = None
    polygon_category: Optional[str] = None
    notes: Optional[str] = None
    sheet_length: Optional[float] = None
    sheet_width: Optional[float] = None
    flap_dimension: Optional[float] = None
    piece_weight: Optional[float] = None
    total_weight: Optional[float] = None
    total_length: Optional[float] = None
    rolls_weight: Optional[float] = None
    waste_weight: Optional[float] = None
    expected_weight: Optional[float] = None
    ton_price: Optional[float] = None
    cost: Optional[float] = None
    currency: Optional[str] = None
    type: Optional[str] = None
    accounting_currency_account_id: Optional[int] = None
    currency_account: Optional[CurrencyAccountOut] = None  


class FlutCreate(BaseModel):
    layer_number: int
    paper_type: str
    supplier: Optional[str] = None
    weight: Optional[float] = None
    
class AmericanBoxCreate(AmericanBoxBase):
    flutes: List[FlutCreate] = []
    item_name: Optional[str] = None
    steps: Optional[List[OrderStepCreate]] = [] 

class AmericanBoxOut(AmericanBoxBase):
    id: int
    created_at: datetime
    updated_at: datetime
    flutes: List[FlutOut] = []
    order_steps: List[OrderStepResponse] = []
    item_name: Optional[str] = None
    form_number: Optional[str] = None  
    currency_account: Optional[CurrencyAccountOut] = None
    class Config:
        from_attributes = True  
    
    @root_validator(pre=True)
    def extract_form_number(cls, values):
        if isinstance(values, dict):
            form = values.get('form')
            if form and hasattr(form, 'form_number'):
                values['form_number'] = form.form_number
        else:
            if hasattr(values, 'form') and values.form:
                values = values.__dict__
                values['form_number'] = values['form'].form_number
        return values
    
class AmericanBoxOutWithSerialNumber(AmericanBoxOut):
    serial_number: Optional[str] = None

