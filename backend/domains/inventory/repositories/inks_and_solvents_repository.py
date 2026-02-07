from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from shared.base import BaseRepository
from domains.inventory.models.ink_and_solvents import InksandSolvents
from sqlalchemy.orm import Session 
from fastapi import HTTPException, status

class InksandSolventsRepository(BaseRepository[InksandSolvents]):
    def __init__(self, db: Session): 
        super().__init__(InksandSolvents, db) 

    def create_ink_and_solvent(self, obj: InksandSolvents) -> InksandSolvents:
        purchase_order = (
            self.db.query(ComponentPurchaseOrder)
            .filter(ComponentPurchaseOrder.id == obj.po_id)
            .first()
        )

        purchase_order.status = "received"
        self.db.commit()
        self.db.refresh(purchase_order)

        data = {k: v for k, v in obj.__dict__.items() if k != "_sa_instance_state"}
        return super().create(data)
    
    def deduct_quantity(self, id: int, quantity: int, weight:float) -> InksandSolvents:
        ink_and_solvent = self.db.query(InksandSolvents).filter(InksandSolvents.id == id).first()
        if ink_and_solvent:
            if ink_and_solvent.quantity >= quantity and ink_and_solvent.weight >= weight:
                ink_and_solvent.quantity -= quantity
                ink_and_solvent.weight -= weight
                self.db.commit()
                self.db.refresh(ink_and_solvent)
                return ink_and_solvent
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient quantity or weight available"
                )
        return None
    