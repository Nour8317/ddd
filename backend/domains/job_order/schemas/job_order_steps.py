from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobOrderStepBase(BaseModel):
    job_order_id: int
    step: str
    status: str
    start_time: Optional[datetime] = None
    stop_time: Optional[datetime] = None
    reactivate_time: Optional[datetime] = None
    stop_reason: Optional[str] = None
    production_quantity: Optional[int] = 0
    waste_quantity: Optional[int] = 0


class JobOrderStepCreate(JobOrderStepBase):
    pass


class JobOrderStepUpdate(BaseModel):
    step: Optional[str] = None
    status: Optional[str] = None
    start_time: Optional[datetime] = None
    stop_time: Optional[datetime] = None
    reactivate_time: Optional[datetime] = None
    stop_reason: Optional[str] = None
    production_quantity: Optional[int] = None
    waste_quantity: Optional[int] = None


class JobOrderStepOut(JobOrderStepBase):
    id: int

    class Config:
        orm_mode = True
