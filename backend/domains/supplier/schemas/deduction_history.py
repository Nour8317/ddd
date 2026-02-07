from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class DeductionHistoryBase(BaseModel):
    deducted_weight: float
    deducted_length: float
    deducted_by: str


class DeductionHistoryCreate(DeductionHistoryBase):
    tape_id: int


class DeductionHistoryResponse(DeductionHistoryBase):
    id: int
    tape_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
