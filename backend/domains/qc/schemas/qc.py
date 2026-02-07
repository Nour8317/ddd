from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.items.schemas.rolls import RollsOut
from domains.job_order.schemas.job_order import JobOrderResponse


class QCBase(BaseModel):
    bct: Optional[str] = None
    weight: Optional[float] = None
    status: Optional[str] = None


    class Config:
        orm_mode = True


class QCCreate(QCBase):
    american_box_job_order_id: Optional[int] = None
    sheet_carton_job_order_id: Optional[int] = None
    rolls_job_order_id: Optional[int] = None



class QCUpdate(QCBase):
    bct: Optional[str] = None
    weight: Optional[float] = None
    status: Optional[str] = None


class QCOut(QCBase):
    id: int
    job_order_id: Optional[int] = None
    job_order: Optional[JobOrderResponse] = None

    american_box: Optional[AmericanBoxOut] = None
    sheet_carton: Optional[SheetCartonOut] = None
    rolls: Optional[RollsOut] = None
    created_at: Optional[datetime] = None
    class Config:
        orm_mode = True

class QCResponse(QCBase):
    id: int
    job_order_id: Optional[int] = None
    job_order: Optional[JobOrderResponse] = None
    item_id: Optional[int] = None
    # job_order_american_box: Optional[JobOrderAmericanBox] = None
    # job_order_sheet_carton: Optional[JobOrderSheetCarton] = None
    # job_order_rolls: Optional[JobOrderRolls] = None

    american_box: Optional[AmericanBoxOut] = None
    sheet_carton: Optional[SheetCartonOut] = None
    rolls: Optional[RollsOut] = None
    created_at: Optional[datetime] = None

    class Config:
        orm_mode = True