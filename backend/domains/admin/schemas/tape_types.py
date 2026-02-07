from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class TapeTypesBase(BaseModel):
    type_name: Optional[str] = None
    code: Optional[str] = None

class TapeTypesCreate(TapeTypesBase):
    pass

class TapeTypesUpdate(TapeTypesBase):
    pass

class TapeTypesResponse(TapeTypesBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
