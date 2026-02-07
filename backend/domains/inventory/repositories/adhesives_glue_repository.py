from sqlalchemy.orm import Session
from typing import Optional, List
from domains.inventory.models.adhesives_glue import AdhesivesGlue
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from shared.base import BaseRepository
from fastapi import HTTPException, status

class AdhesivesGlueRepository(BaseRepository[AdhesivesGlue]):
    def __init__(self, db: Session):
        super().__init__(AdhesivesGlue, db)

    def create_adhesive_glue(self, obj: dict) -> AdhesivesGlue:
        purchase_order = (
            self.db.query(ComponentPurchaseOrder)
            .filter(ComponentPurchaseOrder.id == obj.get("po_id"))
            .first()
        )

        if purchase_order:
            purchase_order.status = "received"
            self.db.commit()
            self.db.refresh(purchase_order)


        return super().create(obj)

    def get_by_supplier(self, supplier_name: str) -> List[AdhesivesGlue]:
        return self.db.query(AdhesivesGlue).filter(AdhesivesGlue.supplier_name == supplier_name).all()

    def get_by_type(self, material_type: str) -> List[AdhesivesGlue]:
        return self.db.query(AdhesivesGlue).filter(AdhesivesGlue.material_type == material_type).all()
    
    def deduct_quantity(self, id: int, quantity: int, weight:float) -> Optional[AdhesivesGlue]:
        adhesive_glue = self.db.query(AdhesivesGlue).filter(AdhesivesGlue.id == id).first()
        if adhesive_glue:
            if adhesive_glue.quantity >= quantity and adhesive_glue.weight >= weight:
                adhesive_glue.weight -= weight
                adhesive_glue.quantity -= quantity
                self.db.commit()
                self.db.refresh(adhesive_glue)
                return adhesive_glue
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient quantity available"
                )
        return None
