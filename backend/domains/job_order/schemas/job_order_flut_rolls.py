from pydantic import BaseModel
from typing import Optional

class FlutAssociationCreate(BaseModel):
    item_type: str
    item_ids: list[int]
    layer_number: int


class JobOrderFlutRollBase(BaseModel):
    american_box_id: Optional[int] = None
    sheet_carton_id: Optional[int] = None
    roll_id: Optional[int] = None
    job_order_id: int
    flut_id: int
    paper_roll_id: Optional[int] = None
    layer_number: int

