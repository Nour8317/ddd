from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from domains.client.schemas.client import ClientOut
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.items.schemas.rolls import RollsOut

class OrderPortalBase(BaseModel):
    client_id: Optional[int] = None
    item: Optional[str] = None
    american_box_id: Optional[int] = None
    sheet_carton_id: Optional[int] = None
    rolls_id: Optional[int] = None
    quantity: Optional[int] = None
    notes: Optional[str] = None
    status: Optional[str] = "pending"
    started_at: Optional[datetime] = None

class OrderPortalCreate(OrderPortalBase):
    pass

class OrderPortalUpdate(OrderPortalBase):
    pass

class OrderPortalRead(OrderPortalBase):
    id: int
    job_order_id: Optional[int] = None
    client: Optional[ClientOut] = None
    american_box: Optional[AmericanBoxOut] = None
    sheet_carton: Optional[SheetCartonOut] = None
    rolls: Optional[RollsOut] = None
    created_at: Optional[datetime] = None

    class Config:
        orm_mode = True
