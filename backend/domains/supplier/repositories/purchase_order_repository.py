from operator import and_
from shared.base import BaseRepository
from domains.supplier.models.purchase_order import PurchaseOrder
from sqlalchemy.orm import joinedload
from domains.supplier.models.goods_received_note import GoodsReceivedNote

class PurchaseOrderRepository(BaseRepository[PurchaseOrder]):
    def __init__(self, db):
        super().__init__(PurchaseOrder, db)


    def get(self, id: int) -> PurchaseOrder:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))  
            .filter(PurchaseOrder.id == id)
            .first()
        )

    def get_all(self) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))
            .all()
        )

    def get_by_po_number(self, po_number: str) -> PurchaseOrder:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))  
            .filter(PurchaseOrder.po_number == po_number)
            .first()
        )
    
    def get_by_supplier_product(self, supplier_product_id: int) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))  
            .filter(PurchaseOrder.supplier_product_id == supplier_product_id)
            .all()
        )
    
    def get_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))  
            .filter(PurchaseOrder.supplier_id == supplier_id)
            .all()
        )
    
    
    def get_invoiced_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))
            .filter(
                and_(
                    PurchaseOrder.supplier_id == supplier_id,
                    PurchaseOrder.status == 'Invoiced'
                )
            )
            .all()
        )

    def get_pending_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))
            .filter(
                and_(
                    PurchaseOrder.supplier_id == supplier_id,
                    PurchaseOrder.status == 'Pending'
                )
            )
            .all()
        )
    
    def get_received_po_by_supplier(
        self,
        supplier_id: int
    ) -> list[PurchaseOrder]:

        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product))
            .options(joinedload(PurchaseOrder.goods_received_notes))
            .options(
                joinedload(PurchaseOrder.goods_received_notes),
                joinedload(PurchaseOrder.supplier_product)
                # .joinedload(GoodsReceivedNote.batch)
            )
            .filter(    
                and_(
                    PurchaseOrder.supplier_id == supplier_id,
                    PurchaseOrder.status == "received",
                )
            )
            .all()
        )
    
    def get_po_with_supplier(self) -> PurchaseOrder:
        return (
            self.db.query(PurchaseOrder)
            .options(
                joinedload(PurchaseOrder.product),
                joinedload(PurchaseOrder.supplier)
            )
            .all()
        )
    
    def get_po_by_id_with_supplier(self, id: int) -> PurchaseOrder:
        return (
            self.db.query(PurchaseOrder)
            .options(
                joinedload(PurchaseOrder.product),
                joinedload(PurchaseOrder.supplier)
            )
            .filter(PurchaseOrder.id == id)
            .first()
        )

    def get_received_purchase_orders(self,id:int) -> list[PurchaseOrder]:
        return (
            self.db.query(PurchaseOrder)
            .options(joinedload(PurchaseOrder.product),
                     joinedload(PurchaseOrder.supplier))
            .filter(PurchaseOrder.id == id, PurchaseOrder.status == 'received')
            .first()
        )