from typing import Union
from datetime import datetime
from typing import Optional, List, Literal
from pydantic import BaseModel
from domains.items.schemas.american_box import AmericanBoxOut
from domains.inventory.schemas.paper_roll import PaperRollOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.items.schemas.rolls import RollsOut
from domains.client.schemas.client import ClientOut
from domains.items.schemas.flut import FlutOut
from domains.items.schemas.order_steps import OrderStepResponse
from domains.job_order.schemas.job_order_layer import JobOrderLayerOut
from domains.job_order.schemas.job_order_analytics import JobOrderAnalyticsOut

class JobOrderItemCreate(BaseModel):
    item_type: Literal["american_box", "rolls", "sheet_carton"]
    item_id: Optional[int] = None
    number_of_outs: int
    quantity: int

class JobOrderCreate(BaseModel):
    order_portal_ids: List[int]
    client_ids: List[int]                 
    order_type: Literal["single", "double"]
    expected_trim_weight: Optional[float] = 0.0
    expected_trim_percentage: Optional[float] = 0.0
    itemId_for_quantity: int
    roll_width: List[float] 
    items: List[JobOrderItemCreate] = None


class JobOrderFlutRollOut(BaseModel):
    id: int
    layer_number: Optional[int] = None
    remaining_weight: Optional[float] = None
    calculated_weight: Optional[float] = None
    # waste_weight: Optional[float] = None
    # weight_for_return: Optional[float] = None
    flut: Optional[FlutOut] = None
    paper_roll: Optional[PaperRollOut] = None

    class Config:
        from_attributes = True


class FlutRollOut(BaseModel):
    id: int
    flut_id: int
    flut: FlutOut 
    american_box_id: Optional[int] = None
    sheet_carton_id: Optional[int] = None
    roll_id: Optional[int] = None
    serial_number: Optional[str] = None
    paper_roll_id: Optional[int] = None
    job_order_id: int
    layer_number: int
    # allocated_width: Optional[float] = None
 
    # remaining_weight: Optional[float] = None
    # weight_for_return: Optional[float] = None
    # waste_weight: Optional[float] = None
    user_id: Optional[int] = None  
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    # calculated_weight: Optional[float] = None

    class Config:
        from_attributes = True


        
class JobOrderItemOut(BaseModel):
    id: int
    job_order_id: int
    item_type: str
    item_id: int
    sheet_length: Optional[float] = None
    sheet_width: Optional[float] = None
    quantity: Optional[int] = None  
    number_of_outs: Optional[int] = None
    produced_weight: Optional[float] = None
    total_waste: Optional[float] = None
    stored_quantity: Optional[int] = None
    serial : Optional[str] = None
    item_data: Optional[Union[AmericanBoxOut, SheetCartonOut, RollsOut]] = None
    flut_rolls: List[FlutRollOut] = []
    # job_order_layers: List[JobOrderLayerOut] = []
    order_steps: List[OrderStepResponse] = []

    class Config:
        from_attributes = True  

class JobOrderOut(BaseModel):
    id: int
    order_type: str
    working_width: float
    meter_length: Optional[float] = None 
    status: Optional[str] = None        
    progress: Optional[float] = None    
    started_at: Optional[datetime] = None  
    ended_at: Optional[datetime] = None    
    items: List[JobOrderItemOut] = None
    job_order_layers : List[JobOrderLayerOut] = []
    analytics: Optional[JobOrderAnalyticsOut] = None
    clients: List[ClientOut]  

    class Config:
        from_attributes = True

class DitailedJobOrderOut(JobOrderOut):
    flut_rolls: Optional[List[JobOrderFlutRollOut]] = None

    class Config:
        orm_mode = True



class JobOrderPortalOut(BaseModel):
    id: int
    order_type: Optional[str] = None
    working_width: Optional[float] = None
    meter_length: Optional[float] = None 
    status: Optional[str] = None        
    progress: Optional[float] = None    
    started_at: Optional[datetime] = None  
    ended_at: Optional[datetime] = None    


    class Config:
        from_attributes = True

class JobOrderResponse(BaseModel):
    id: int
    order_type: str
    working_width: float
    meter_length: Optional[float] = None  
    calculated_weight: Optional[float] = None
    expected_trim_weight: Optional[float] = 0.0
    expected_trim_percentage: Optional[float] = 0.0
    status: Optional[str] = None       
    progress: Optional[float] = None   
    total_produced_weight: Optional[float] = None   
    total_waste_weight: Optional[float] = None   
    total_trim_waste: Optional[float] = None   
    started_at: Optional[datetime] = None  
    ended_at: Optional[datetime] = None    
    items:Optional[List[JobOrderItemOut]] = None
    clients: Optional[List[ClientOut]] = None
    job_order_layers: List[JobOrderLayerOut] = []
    analytics: Optional[JobOrderAnalyticsOut] = None

    class Config:
        from_attributes = True

class FlutWeight(BaseModel):
    weight: float

class RollJobOrderCreate(BaseModel):
    client_ids: List[int]
    order_portal_ids: List[int]
    roll_id: int
    meter_length: float
    roll_width: List[float]
    quantity: int


class JobOrderOnlyOut(BaseModel):
    id: int
    working_width: float
    calculated_weight: Optional[float]
    order_type: str
    meter_length: Optional[float]
    roll_width: Optional[float]
    expected_trim_weight: Optional[float] = 0.0
    expected_trim_percentage: Optional[float] = 0.0
    status: str
    progress: Optional[str]
    created_at: datetime
    started_at: Optional[datetime]
    ended_at: Optional[datetime]

    class Config:
        orm_mode = True