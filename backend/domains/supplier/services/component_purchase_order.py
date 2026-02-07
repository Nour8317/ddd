from datetime import datetime
from decimal import Decimal
from sqlalchemy.orm import Session
from fastapi import HTTPException
from domains.supplier.repositories.component_purchase_order_repository import ComponentPurchaseOrderRepository
from domains.supplier.repositories.supplier_component_repository import SupplierComponentRepository
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from domains.supplier.schemas.component_purchase_order import ComponentPurchaseOrderCreate, ComponentPurchaseOrderRead
from domains.supplier.models.component import Component

class ComponentPurchaseOrderService:
    def __init__(self, db: Session):
        self.repo = ComponentPurchaseOrderRepository(db)
        self.supplier_component_repo = SupplierComponentRepository(db)
        self.db = db

    def create(self, obj_in: ComponentPurchaseOrderCreate) -> ComponentPurchaseOrder:
        supplier_component = self.supplier_component_repo.get(obj_in.supplier_component_id)
        if not supplier_component:
            raise HTTPException(status_code=404, detail="Supplier component not found")

        total_price = Decimal(str(obj_in.weight_in_tons)) * Decimal(str(supplier_component.price))
        
        component = self.db.query(Component).filter(Component.id == supplier_component.component_id).first()
        if(component.category_type == "Tapes"):
            po_type = "tapes"
        else:
            po_type = "components"

        data = {
            "supplier_component_id": obj_in.supplier_component_id,
            "supp_currency_account_id": supplier_component.supp_currency_account_id,
            "supplier_id": supplier_component.supplier_id,
            "component_id": supplier_component.component_id,
            "unit": supplier_component.unit,
            "currency": supplier_component.currency,
            "weight_in_tons": obj_in.weight_in_tons,
            "quantity": obj_in.quantity,
            "description": obj_in.description,
            "expected_delivery_date": obj_in.expected_delivery_date,
            "total_amount": total_price,
            "status": "Pending",
            "po_type": po_type
        }

        today_str = datetime.utcnow().date().strftime("%Y%m%d")
        created_po = self.repo.create(data)
        if(component.category_type == "Tapes"):
            po_type = "tapes"
            po_number = f"TPO-{today_str}-{created_po.id}"
        else:
            po_type = "components"
            po_number = f"CPO-{today_str}-{created_po.id}"

        updated_po = self.repo.update(created_po.id, {"po_number": po_number})
        return updated_po

    def get(self, id: int) -> ComponentPurchaseOrder:
        return self.repo.get(id)

    def get_tapes_po(self):
        return self.repo.get_tapes_purchase_orders()
    
    def get_tapes_pending_po(self, supplier_id:int):
        return self.repo.get_tapes_pending_purchase_orders(supplier_id)
    
    def get_tapes_received_po(self, supplier_id: int):
        pos = self.repo.get_tapes_received_purchase_orders(supplier_id)
        return pos  

    def get_by_po_number(self, po_number: str) -> ComponentPurchaseOrder:
        return self.repo.get_by_po_number(po_number)

    def get_by_supplier_component(self, supplier_component_id: int) -> list[ComponentPurchaseOrder]:
        return self.repo.get_by_supplier_component(supplier_component_id)

    def get_by_supplier(self, supplier_id: int) -> list[ComponentPurchaseOrder]:
        result = self.repo.get_by_supplier(supplier_id)
        if not result:
            raise HTTPException(status_code=404, detail="not found")
        return result
    
    def get_all_by_supplier(self, supplier_id: int) -> list[ComponentPurchaseOrder]:
        result = self.repo.get_all_by_supplier(supplier_id)
        if not result:
            raise HTTPException(status_code=404, detail="not found")
        return result
    
    def get_pending_by_supplier(self, supplier_id: int):
        result = self.repo.get_pending_by_supplier(supplier_id)
        if not result:
            raise HTTPException(status_code=404, detail="no pending purchase orders found")
        return result
    
    def get_received_by_supplier(self, supplier_id: int):
        pos = self.repo.get_received_by_supplier(supplier_id)
        return [ComponentPurchaseOrderRead.from_orm(po) for po in pos]  

    def list(self):
        return self.repo.get_all()

    def update(self, id: int, data: dict):
        return self.repo.update(id, data)

    def delete(self, id: int):
        return self.repo.delete(id)

    def get_by_status(self, status: str):
        return self.repo.get_po_by_status(status)
    
    def get_all(self):
        return self.repo.get_all()
