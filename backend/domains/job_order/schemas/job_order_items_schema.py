from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.rolls import RollsOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.job_order.schemas.job_order import JobOrderPortalOut
from domains.job_order.schemas.production_line import ProductionLineOut
from domains.client.schemas.client import ClientOut

class StorageBatchOut(BaseModel):
    id: int
    quantity: int
    batch_serial: str
    pallet_index: Optional[int]
    status: Optional[str]
    carton_length :Optional[float]
    carton_width : Optional[float]
    carton_height : Optional[float]
    sheet_length : Optional[float]
    client_name : Optional[str]
    unit_price : Optional[float]
    class Config:
        from_attributes = True

class StorageOut(BaseModel):
    id: int
    weight: float
    quantity: int
    batches: List[StorageBatchOut] = []
    # serial_number: str

    model_config = {
        "from_attributes": True
    }


class QCBase(BaseModel):
    id: int
    bct: Optional[str]
    weight: Optional[float]
    status: Optional[str]

    model_config = {
        "from_attributes": True
    }

class JobOrderAmericanBoxOut(BaseModel):
    id: int
    quantity: Optional[int]
    number_of_outs: Optional[int]
    job_order_id : int
    status: Optional[str]
    american_box: AmericanBoxOut
    serial_number : Optional[str]
    unit_price:Optional[float]= 0 
    storage: Optional[StorageOut]  
    stored_at: Optional[datetime]
    shipped_at: Optional[datetime]
    production_lines: List[ProductionLineOut] = []

    model_config = {
        "from_attributes": True
    }

class JobOrderRollsOut(BaseModel):
    id: int
    quantity: Optional[int]
    # number_of_outs: Optional[int]
    job_order_id : int
    status: Optional[str]
    stored_quantity:Optional[float]= 0 
    unit_price:Optional[float]= 0 
    roll: RollsOut
    serial_number : Optional[str]
    storage: Optional[StorageOut]  
    stored_at: Optional[datetime]
    shipped_at: Optional[datetime]
    production_lines: List[ProductionLineOut] = []

    model_config = {
        "from_attributes": True
    }

class JobOrderSheetCartonOut(BaseModel):
    id: int
    quantity: Optional[int]
    number_of_outs: Optional[int]
    job_order_id : int
    status: Optional[str]
    stored_quantity:Optional[float]= 0 
    unit_price:Optional[float]= 0 
    sheet_carton: SheetCartonOut
    serial_number : Optional[str]
    storage: Optional[StorageOut]  
    stored_at: Optional[datetime]
    shipped_at: Optional[datetime]
    production_lines: List[ProductionLineOut] = []

    model_config = {
        "from_attributes": True
    }

class JobOrderItemsResponse(BaseModel):
    american_boxes: list[JobOrderAmericanBoxOut] = []
    rolls: list[JobOrderRollsOut] = []
    sheet_cartons: list[JobOrderSheetCartonOut] = []
    
    model_config = {
        "from_attributes": True
    }



class JobOrderAmericanBoxDetailsOut(BaseModel):
    id: int
    quantity: Optional[int]
    number_of_outs: Optional[int] = None
    job_order_id : int
    status: Optional[str]
    stored_quantity:Optional[float]= 0 
    unit_price:Optional[float]= 0 
    american_box: Optional[AmericanBoxOut] = None
    job_order: Optional[JobOrderPortalOut] = None
    client: Optional[ClientOut] = None
    serial_number : Optional[str]
    storage: Optional[StorageOut] 

    stored_at: Optional[datetime]
    shipped_at: Optional[datetime]
    production_lines: List[ProductionLineOut] = []
    qc: Optional[QCBase] = None
    model_config = {
        "from_attributes": True
    }

class JobOrderRollsDetailsOut(BaseModel):
    id: int
    quantity: Optional[int]
    # number_of_outs: Optional[int]
    job_order_id : int
    status: Optional[str]
    roll: Optional[RollsOut] = None
    stored_quantity:Optional[float]= 0 
    unit_price:Optional[float]= 0 
    job_order: Optional[JobOrderPortalOut] = None
    client: Optional[ClientOut] = None
    serial_number : Optional[str]
    storage: Optional[StorageOut] 
    stored_at: Optional[datetime]
    shipped_at: Optional[datetime]
    production_lines: List[ProductionLineOut] = []
    qc: Optional[QCBase] = None
    model_config = {
        "from_attributes": True
    }

class JobOrderSheetCartonDetailsOut(BaseModel):
    id: int
    quantity: Optional[int]
    number_of_outs: Optional[int] = None
    job_order_id : int
    status: Optional[str]
    sheet_carton: Optional[SheetCartonOut] = None
    job_order: Optional[JobOrderPortalOut] = None
    client: Optional[ClientOut] = None
    serial_number : Optional[str]
    storage: Optional[StorageOut] 
    unit_price:Optional[float]= 0 
    stored_at: Optional[datetime]
    stored_quantity: Optional[float] = 0
    shipped_at: Optional[datetime]
    qc: Optional[QCBase] = None
    production_lines: List[ProductionLineOut] = []
    model_config = {
        "from_attributes": True
    }
