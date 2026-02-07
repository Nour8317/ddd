from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from domains.job_order.schemas.flut_roll_paper_associations import FlutRollPaperAssociationOut

class JobOrderLayerOut(BaseModel):
    id: int
    job_order_id: int
    layer_number: int
    allocated_width: Optional[float] = None
    trim_waste: Optional[float] = None
    calculated_weight: Optional[float] = None
    remaining_weight: Optional[float] = None
    paper_type: str
    GSM: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class JobOrderLayerOutWithROlls(BaseModel):
    id: int
    job_order_id: int
    layer_number: int
    allocated_width: Optional[float] = None
    trim_waste: Optional[float] = None
    calculated_weight: Optional[float] = None
    remaining_weight: Optional[float] = None
    paper_type: str
    GSM: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    roll_associations: List[FlutRollPaperAssociationOut] = []

    class Config:
        from_attributes = True