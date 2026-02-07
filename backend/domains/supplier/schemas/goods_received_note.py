from pydantic import BaseModel
from typing import Optional, TYPE_CHECKING
from datetime import datetime
from domains.supplier.schemas.purchase_order import PurchaseOrderRead
from domains.supplier.schemas.product import ProductResponse
from domains.inventory.schemas.raw_material import RawMaterialOut

# if TYPE_CHECKING:
#     from domains.supplier.schemas.component_purchase_order import ComponentPurchaseOrderRead

class GoodsReceivedNoteBase(BaseModel):
    purchase_order_id: Optional[int] = None
    product_id: Optional[int] = None
    supplier_weight_tons: float
    received_weight_tons: float
    received_quantity: Optional[float] = None
    batch_no: Optional[int] = None
    component_purchase_order_id: Optional[int] = None
    notes: Optional[str] = None


class GoodsReceivedNoteCreate(GoodsReceivedNoteBase):
    pass


class GoodsReceivedNoteUpdate(GoodsReceivedNoteBase):
    supplier_weight_tons: Optional[float] = None
    received_weight_tons: Optional[float] = None
    received_quantity: Optional[float] = None
    batch_no: Optional[int] = None
    notes: Optional[str]
    status: Optional[str]


class GoodsReceivedNoteResponse(GoodsReceivedNoteBase):
    id: int
    grn_number: str
    status: str
    received_by: int
    received_at: datetime
    purchase_order: Optional[PurchaseOrderRead] = None
    # component_purchase_order: Optional["ComponentPurchaseOrderRead"] = None
    product: Optional[ProductResponse] = None
    batch: Optional[RawMaterialOut] = None

    class Config:
        orm_mode = True
        from_attributes = True
