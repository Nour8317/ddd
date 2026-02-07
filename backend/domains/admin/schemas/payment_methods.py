from pydantic import BaseModel
from typing import Optional, Any, Dict
from datetime import datetime


class PaymentMethodBase(BaseModel):
    name: str
    description: Optional[str] = None
    type: Optional[str] = None
    attributes: Optional[dict] = None  

class PaymentMethodCreate(PaymentMethodBase):
    pass


class PaymentMethodUpdate(PaymentMethodBase):
    pass


class PaymentMethodResponse(PaymentMethodBase):
    id: int
    created_at: Optional[datetime]

    class Config:
        from_attributes = True



