from datetime import datetime
from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class TonPriceHistoryBase(BaseModel):
    supplier_product_id: int
    ton_price: Decimal
    currency: str
    changed_by: Optional[int] = None
    changed_at: datetime = None
    reason: Optional[str] = None

class TonPriceHistoryCreate(TonPriceHistoryBase):
    pass

class TonPriceHistoryUpdate(TonPriceHistoryBase):
    pass

class TonPriceHistoryResponse(TonPriceHistoryBase):
    id: int

    class Config:
        orm_mode = True
