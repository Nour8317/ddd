from pydantic import BaseModel
from datetime import datetime


class JobOrderItemBase(BaseModel):
    job_order_id: int
    item_id: int  

class JobOrderAmericanBoxCreate(JobOrderItemBase):
    american_box_id: int

class JobOrderSheetCartonCreate(JobOrderItemBase):
    sheet_carton_id: int

class JobOrderRollsCreate(JobOrderItemBase):
    roll_id: int


class JobOrderAmericanBox(JobOrderAmericanBoxCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class JobOrderSheetCarton(JobOrderSheetCartonCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class JobOrderRolls(JobOrderRollsCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


