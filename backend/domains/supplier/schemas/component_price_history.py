from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class ComponentPriceHistoryBase(BaseModel):
    supplier_component_id: int
    unit: Optional[str] = None
    price: Optional[float] = None
    currency: Optional[str] = None
    changed_by: Optional[int] = None
    changed_at: Optional[datetime] = None
    reason: Optional[str] = None


class ComponentPriceHistoryCreate(ComponentPriceHistoryBase):
    pass


class ComponentPriceHistoryRead(ComponentPriceHistoryBase):
    id: int

    class Config:
        orm_mode = True