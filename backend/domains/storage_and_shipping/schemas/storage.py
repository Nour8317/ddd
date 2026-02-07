from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional, Union
from domains.client.schemas.client import ClientOut
from domains.job_order.schemas.job_order import JobOrderPortalOut
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.items.schemas.rolls import RollsOut
from domains.job_order.schemas.job_order_items_schema import JobOrderAmericanBoxDetailsOut, JobOrderRollsDetailsOut, JobOrderSheetCartonDetailsOut


class StorageBatchCreate(BaseModel):
    quantity: int
    class Config:
        from_attributes = True
        arbitrary_types_allowed = True



class StorageBatchOut(BaseModel):
    id: int
    quantity: int
    batch_serial: str
    pallet_index: Optional[int]
    status: Optional[str]
    carton_length : Optional[float]
    carton_width : Optional[float]
    carton_height : Optional[float]
    client_name : Optional[str]
    sheet_length: Optional[float]
    unit_price : Optional[float]
    class Config:
        from_attributes = True


class StorageCreate(BaseModel):
    weight: float
    quantity: int
    serial_number : str
    batches: List[StorageBatchCreate] = []
    class Config:
        from_attributes = True
        arbitrary_types_allowed = True

class StorageOut(BaseModel):
    id: int
    weight: Optional[float] = None
    quantity: int
    serial_number: Optional[str] =  None

    class Config:
        orm_mode = True

class SerialsOut(BaseModel):
    serial_numbers: List[str]
    class Config:
        orm_mode = True


class StorageResponse(BaseModel):
    id: int
    weight: float
    quantity: int
    car_number: Optional[str] = None
    driver_name: Optional[str] = None
    order_type: Optional[str] = None
    shipped_by: Optional[str] = None
    batches: List[StorageBatchOut] = []
    created_at: Optional[datetime] = None

    job_order_american_box_id: Optional[int]
    job_order_rolls_id: Optional[int]
    job_order_sheet_carton_id: Optional[int]

    item_data: Optional[Union[AmericanBoxOut, RollsOut, SheetCartonOut]]

    job_order_item: Optional[
        Union[
            JobOrderAmericanBoxDetailsOut,
            JobOrderRollsDetailsOut,
            JobOrderSheetCartonDetailsOut
        ]
    ]

    portal: Optional[JobOrderPortalOut]
    client: Optional[ClientOut]

    class Config:
        from_attributes = True
        arbitrary_types_allowed = True



class StorageShip(BaseModel):
    serial_numbers: List[str]
    car_number: Optional[str] = None
    driver_name: Optional[str] = None
    order_type: Optional[str] = None
    shipped_by: Optional[str] = None
    class Config:
        from_attributes = True
        arbitrary_types_allowed = True