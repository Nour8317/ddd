from pydantic import BaseModel
from typing import Optional

class TapeSummaryBase(BaseModel):
    item: Optional[str] = None
    width: Optional[float] = None
    thickness: Optional[float] = None
    total_quantity: Optional[int] = None
    total_gross_weight: Optional[float] = None



class TapeSummaryOut(TapeSummaryBase):
    id: int

    class Config:
        orm_mode = True
