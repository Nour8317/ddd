from operator import and_
from sqlalchemy.orm import Session, joinedload
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from domains.supplier.models.supplier_component import SupplierComponent
from shared.base import BaseRepository


class ComponentPurchaseOrderRepository(BaseRepository[ComponentPurchaseOrder]):
    def __init__(self, db: Session):
        super().__init__(ComponentPurchaseOrder, db)

    def get(self, id: int) -> ComponentPurchaseOrder:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component)
                .joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(ComponentPurchaseOrder.id == id)
            .first()
        )

    def get_all(self) -> list[ComponentPurchaseOrder]:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component)
                .joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .all()
        )

    def get_by_po_number(self, po_number: str) -> ComponentPurchaseOrder:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(ComponentPurchaseOrder.po_number == po_number)
            .first()
        )

    def get_by_supplier_component(self, supplier_component_id: int) -> list[ComponentPurchaseOrder]:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(ComponentPurchaseOrder.supplier_component_id == supplier_component_id)
            .all()
        )

    def get_by_supplier(self, supplier_id: int) -> list[ComponentPurchaseOrder]:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(
                ComponentPurchaseOrder.supplier_id == supplier_id,
                ComponentPurchaseOrder.status != "Pending"
            )
            .all()
        )
    
    def get_all_by_supplier(self, supplier_id: int) -> list[ComponentPurchaseOrder]:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(
                ComponentPurchaseOrder.supplier_id == supplier_id
            )
            .all()
        )
    
    def get_tapes_purchase_orders(self):
        return (
            self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.po_type == "tapes").all()
        )
    
    def get_tapes_pending_purchase_orders(self,supplier_id:int):
        return (
            self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.po_type == "tapes", ComponentPurchaseOrder.status == "Pending",ComponentPurchaseOrder.supplier_id == supplier_id).all()
        )
    
    # def get_tapes_received_purchase_orders(self, supplier_id:int):
    #     return (
    #         self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.po_type == "tapes", ComponentPurchaseOrder.status == "received", ComponentPurchaseOrder.supplier_id == supplier_id).all()
    #     )
    
    def get_pending_by_supplier(self, supplier_id: int):
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(
                ComponentPurchaseOrder.supplier_id == supplier_id,
                ComponentPurchaseOrder.status == "Pending"
            )
            .all()
        )
    

    def get_received_by_supplier(self, supplier_id: int):
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.supplier),
                joinedload(ComponentPurchaseOrder.goods_received_notes),
            )
            .filter(
                ComponentPurchaseOrder.supplier_id == supplier_id,
                ComponentPurchaseOrder.status == "received",
            )
            .all()
        )
    
    def get_tapes_received_purchase_orders(self, supplier_id: int):
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),  
                # joinedload(ComponentPurchaseOrder.supplier),
                joinedload(ComponentPurchaseOrder.goods_received_notes),
            )
            .filter(
                ComponentPurchaseOrder.status == "received",
                ComponentPurchaseOrder.supplier_id == supplier_id,
            )
            .all()
        )


    def get_po_by_status(self, status: str) -> list[ComponentPurchaseOrder]:
        return (
            self.db.query(ComponentPurchaseOrder)
            .options(
                joinedload(ComponentPurchaseOrder.supplier_component).joinedload(SupplierComponent.component),
                joinedload(ComponentPurchaseOrder.currency_account),
                joinedload(ComponentPurchaseOrder.supplier),
            )
            .filter(ComponentPurchaseOrder.status == status)
            .all()
        )