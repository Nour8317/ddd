from pydantic import BaseModel
from typing import Optional, Any, Dict
from datetime import datetime

class PaymentMethodAttributeBase(BaseModel):
    payment_method_id: int
    method_attributes: Dict[str, Any]   


class PaymentMethodAttributeCreate(PaymentMethodAttributeBase):
    pass


class PaymentMethodAttributeUpdate(PaymentMethodAttributeBase):
    pass


class PaymentMethodAttributeResponse(PaymentMethodAttributeBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True