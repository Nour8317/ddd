from typing import Optional
from pydantic import BaseModel


class FormBase(BaseModel):
    form_number: Optional[str] = None
    form_design: Optional[str] = None
    design_file: Optional[str] = None
    item_name: Optional[str] = None
    dimensions: Optional[str] = None


class FormCreate(FormBase):
    pass



class FormUpdate(FormBase):
    pass



class FormOut(FormBase):
    id: int

    class Config:
        orm_mode = True
