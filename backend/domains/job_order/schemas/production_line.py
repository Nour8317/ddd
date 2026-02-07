from datetime import datetime, timedelta
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_serializer


class ProductionLineBase(BaseModel):
    step_id: Optional[int] = None
    job_order_id: int
    status: Optional[str] = "completed"
    weight: Optional[float] = None
    length: Optional[float] = None
    width: Optional[float] = None
    quantity: Optional[int] = None




class ProductionLineCreate(ProductionLineBase):
    serial_number: Optional[str] = None
    actual_meter_length: Optional[float] = None
    pass


class ProductionLineUpdate(BaseModel):
    status: Optional[str] = None
    weight: Optional[float] = None
    wast_weight: Optional[float] = None
    wast_quantity: Optional[int] = None
    quantity: Optional[int] = None


class ProductionLineOut(ProductionLineBase):
    id: int
    waste: Optional[float] = None
    production_weight: Optional[float] = None
    sheet_weight: Optional[float] = None
    created_at: datetime
    eta: Optional[timedelta] = None
    actual_meter_length: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)

    @field_serializer("eta")
    def format_eta(self, eta: Optional[timedelta], _info):
        if eta is None:
            return None

        days = eta.days
        hours, remainder = divmod(eta.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        return f"{days}d {hours}h {minutes}m {seconds}s"