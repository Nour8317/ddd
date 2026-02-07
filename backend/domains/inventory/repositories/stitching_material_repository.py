from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from domains.inventory.models.stitching_material import StitchingMaterial
from shared.base import BaseRepository
from fastapi import status


class StitchingMaterialRepository(BaseRepository[StitchingMaterial]):
    def __init__(self, db: Session):
        super().__init__(StitchingMaterial,db)

    def get_all(self) -> List[StitchingMaterial]:
        return self.db.query(StitchingMaterial).all()

    def get_by_id(self, id: int) -> Optional[StitchingMaterial]:
        return self.db.query(StitchingMaterial).filter(StitchingMaterial.id == id).first()

    def create_stitching_material(self, obj: dict) -> StitchingMaterial:
        new_material = StitchingMaterial(**obj)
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
    
    def deduct_quantity(self, id: int, quantity: int, weight:float) -> Optional[StitchingMaterial]:
        stitching_material = self.db.query(StitchingMaterial).filter(StitchingMaterial.id == id).first()
        if stitching_material:
            if stitching_material.quantity >= quantity and stitching_material.weight >= weight:
                stitching_material.weight -= weight
                stitching_material.quantity -= quantity
                self.db.commit()
                self.db.refresh(stitching_material)
                return stitching_material
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient quantity or weight available"
                )
        return None