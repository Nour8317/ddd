from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class TapeBase(BaseModel):
    item: Optional[str] = None
    width: Optional[float] = None
    thickness: Optional[float] = None
    code: Optional[str] = None
    roll_number: Optional[str] = None

    supplier_currency_account_id: Optional[int] = None
    po_id: Optional[int] = None

class TapeCreate(TapeBase):
    gross_weights: List[float]
    pass

class TapeUpdate(TapeBase):
    pass

class TapeResponse(TapeBase):
    supplier_id: Optional[int] = None
    length: Optional[float] = None
    gross_weight: Optional[float] = None
    id: int
    serial_number: Optional[str] = None
    status: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class DeductionHistoryInTape(BaseModel):
    id: int
    deducted_weight: float
    deducted_length: float
    deducted_by: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TapeDetail(TapeResponse):
    deduction_histories: List[DeductionHistoryInTape] = []

    model_config = ConfigDict(from_attributes=True)

