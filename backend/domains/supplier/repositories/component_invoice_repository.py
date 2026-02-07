from sqlalchemy.orm import Session, joinedload
from domains.supplier.models.component_invoice import ComponentInvoice
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from shared.base import BaseRepository


class ComponentInvoiceRepository(BaseRepository[ComponentInvoice]):
    def __init__(self, db: Session):
        super().__init__(ComponentInvoice, db)

    def create_invoice(self, data: dict) -> ComponentInvoice:
        db_obj = ComponentInvoice(**data)
        purchase_order = self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.id == data['component_purchase_order_id']).first()
        if purchase_order:
            purchase_order.status = 'Invoiced'
            self.db.add(purchase_order)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj
    
    def get_invoices_by_supplier(self, supp_id: int):
        return (
            self.db.query(ComponentInvoice)
            .options(
                joinedload(ComponentInvoice.supplier),
                joinedload(ComponentInvoice.purchase_order),
                joinedload(ComponentInvoice.component),
                # joinedload(ComponentInvoice.currency_account),
                # joinedload(ComponentInvoice.payments),
            )
            .filter(ComponentInvoice.supplier_id == supp_id)
            .all()
        )

    def get_unpaid_invoices_by_supplier(self, supp_id: int):
        return (
            self.db.query(ComponentInvoice)
            .filter(
                ComponentInvoice.supplier_id == supp_id,
                ComponentInvoice.status != "paid"
            )
            .all()
        )
    def get_by_currency_account_id(self, curr_id: int):
        return (
            self.db.query(ComponentInvoice)
            .options(
            joinedload(ComponentInvoice.purchase_order)
            .joinedload(ComponentPurchaseOrder.component)
            )
            .filter(
                ComponentInvoice.supp_currency_account_id == curr_id
            )
            .all()
        ) 
    

