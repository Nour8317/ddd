from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional
from domains.items.schemas.flut import FlutOut
from domains.inventory.schemas.paper_roll import PaperRollOut
from domains.employee.schemas.employee import EmployeeOut


class RollAssociationItem(BaseModel):
    flute_number: int
    paper_roll_serial: str

class RollAssociationRequest(BaseModel):
    associations: List[RollAssociationItem]

class FlutRollPaperAssociationOut(BaseModel):
    id: int
    job_order_layer_id: Optional[int] = None
    paper_roll_id: Optional[int] = None
    allocated_weight: Optional[float] = None
    weight_for_return: Optional[float] = None
    waste_weight: Optional[float] = None
    serial_number: Optional[str] = None
    layer_number: Optional[int] = None
    job_order_id: Optional[int] = None
    user_id: Optional[int] = None
    flute_id: Optional[int] = None
    created_at: Optional[datetime] = None

    flute: Optional[FlutOut] = None
    paper_roll: Optional[PaperRollOut] = None
    user: Optional[EmployeeOut] = None

    class Config:
        orm_mode = True
