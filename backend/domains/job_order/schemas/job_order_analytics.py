from typing import Union
from datetime import datetime
from pydantic import BaseModel

class JobOrderAnalyticsOut(BaseModel):
    total_production_weight: float
    total_waste: float
    trim_waste: float
    actual_waste: float
    actual_meter_length: float
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
