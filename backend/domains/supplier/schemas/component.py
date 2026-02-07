from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class ComponentBase(BaseModel):
    category_type: Optional[str] = None
    material_name: Optional[str] = None
    material_type: Optional[str] = None
    color: Optional[str] = None
    dimensions: Optional[str] = None
    color_code: Optional[str] = None
    sku_code: Optional[str] = None
    length: Optional[float] = None
    width: Optional[float] = None
    thickness: Optional[float] = None
    code: Optional[str] = None
    # is_tape: Optional[bool] = None

class ComponentCreate(ComponentBase):
    pass


class ComponentRead(ComponentBase):
    id: int

    class Config:
        orm_mode = True