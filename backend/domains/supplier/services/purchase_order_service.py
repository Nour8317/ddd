from datetime import datetime
from domains.supplier.repositories.purchase_order_repository import PurchaseOrderRepository
from domains.supplier.repositories.supplier_product_repository import SupplierProductRepository
from domains.supplier.models.purchase_order import PurchaseOrder
from domains.supplier.schemas.purchase_order import PurchaseOrderCreate
from sqlalchemy.orm import Session
from decimal import Decimal
from fastapi import HTTPException

class PurchaseOrderService:
    def __init__(self, db: Session):
        self.repo = PurchaseOrderRepository(db)
        self.supplier_product_repo = SupplierProductRepository(db)

    def create(self, obj_in: PurchaseOrderCreate) -> PurchaseOrder:
        supplier_product = self.supplier_product_repo.get(obj_in.supplier_product_id)
        if not supplier_product:
            raise HTTPException(status_code=400,detail="not supplier product found")

        total_price = Decimal(obj_in.weight_in_tons) * supplier_product.ton_price

        data = {
        "supplier_product_id": obj_in.supplier_product_id,
        "supplier_currency_account_id": supplier_product.supplier_currency_account_id,
        "supplier_id": supplier_product.supplier_id,
        "product_id": supplier_product.product_id,
        "unit": supplier_product.product.base_unit,
        "currency": supplier_product.price_currency,
        "weight_in_tons": obj_in.weight_in_tons,
        "quantity": obj_in.quantity,  
        "description": obj_in.description, 
        "expected_delivery_date": obj_in.expected_delivery_date,
        "total_amount": total_price,
        "status": "Pending"
        }
        today_str = datetime.utcnow().date().strftime('%Y%m%d')
        created_po = self.repo.create(data)
        updated_po = self.repo.update(created_po.id, {"po_number": f"PO-{today_str}-{created_po.id}"})
        return updated_po

    # def get(self, id: int) -> PurchaseOrder:
    #     return self.repo.get(id)

    def get_job_orders(self, id: int) -> PurchaseOrder:
        return self.repo.get_po_by_id_with_supplier(id)

    def get_by_po_number(self, po_number: str) -> PurchaseOrder:
        return self.repo.get_by_po_number(po_number)

    def get_by_supplier_product(self, supplier_product_id: int) -> list[PurchaseOrder]:
        return self.repo.get_by_supplier_product(supplier_product_id)

    def get_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return self.repo.get_by_supplier(supplier_id)

    def get_pending_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return self.repo.get_pending_by_supplier(supplier_id)

    def get_invoiced_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return self.repo.get_invoiced_by_supplier(supplier_id)
    
    def get_received_by_supplier(self, supplier_id: int) -> list[PurchaseOrder]:
        return self.repo.get_received_po_by_supplier(supplier_id)

    def list(self):
        return self.repo.get_all()
    
    def list_with_supplier(self):
        return self.repo.get_po_with_supplier()

    def update(self, id: int, data: dict):
        return self.repo.update(id, data)
    
    def delete(self, id: int):
        return self.repo.delete(id)

    def get_po_by_id_with_supplier(self, id: int) -> PurchaseOrder:
        po = self.repo.get_po_by_id_with_supplier(id)
        if not po:
            raise HTTPException(status_code=404, detail="Purchase order not found")
        return po
