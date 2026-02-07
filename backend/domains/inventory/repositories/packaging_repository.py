from fastapi import HTTPException, status
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from shared.base import BaseRepository
from domains.inventory.models.packaging import Packaging
from sqlalchemy.orm import Session

class PackagingRepository(BaseRepository[Packaging]):
    def __init__(self, db: Session): 
        super().__init__(Packaging, db) 

    def create_packaging(self, obj: dict) -> Packaging:
        purchase_order = self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.id == obj.get("po_id")).first()
        if purchase_order:
            purchase_order.status = "received"
            self.db.commit()
            self.db.refresh(purchase_order)

        return super().create(obj)
    
    def deduct_quantity(self, id: int, quantity: int, weight:float) -> Packaging:
        packaging = self.db.query(Packaging).filter(Packaging.id == id).first()
        if packaging:
            if packaging.quantity >= quantity and packaging.weight >= weight:
                packaging.quantity -= quantity
                packaging.weight -= weight
                self.db.commit()
                self.db.refresh(packaging)
                return packaging
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient quantity or weight available"
                )
        return None