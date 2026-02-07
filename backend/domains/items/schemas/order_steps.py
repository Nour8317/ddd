from pydantic import BaseModel
from typing import Optional
from domains.job_order.schemas.production_line import ProductionLineOut

class OrderStepBase(BaseModel):
    step_name: str
    description: Optional[str] = None
    step_order: int
    status: Optional[str] = "pending"

    american_box_id: Optional[int] = None
    sheet_carton_id: Optional[int] = None
    roll_id: Optional[int] = None

class OrderStepCreate(OrderStepBase):
    pass

class OrderStepUpdate(BaseModel):
    step_name: Optional[str] = None
    description: Optional[str] = None
    step_order: Optional[int] = None
    status: Optional[str] = None

class OrderStepResponse(OrderStepBase):
    id: int
    production_line: Optional[ProductionLineOut] = None
    
    class Config:
        from_attributes = True

