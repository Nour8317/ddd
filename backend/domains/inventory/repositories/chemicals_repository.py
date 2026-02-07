from fastapi import HTTPException
from fastapi import status
from sqlalchemy.orm import Session
from domains.inventory.models.chemicals import Chemicals
from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from domains.inventory.schemas.chemicals import ChemicalsCreate, ChemicalsUpdate

class ChemicalsRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, chemical: ChemicalsCreate):
        db_chemical = Chemicals(**chemical.dict())
        purchase_order = self.db.query(ComponentPurchaseOrder).filter(ComponentPurchaseOrder.id == chemical.po_id).first()
        if purchase_order:
            purchase_order.status = "received"
            self.db.commit()
            self.db.refresh(purchase_order)

        self.db.add(db_chemical)
        self.db.commit()
        self.db.refresh(db_chemical)
        return db_chemical

    def get_all(self):
        return self.db.query(Chemicals).all()

    def get_by_id(self, chemical_id: int):
        return self.db.query(Chemicals).filter(Chemicals.id == chemical_id).first()

    def update(self, chemical_id: int, updated_data: ChemicalsUpdate):
        chemical = self.get_by_id(chemical_id)
        if not chemical:
            return None
        for key, value in updated_data.dict().items():
            setattr(chemical, key, value)
        self.db.commit()
        self.db.refresh(chemical)
        return chemical
    
    def deduct_quantity(self, chemical_id: int, quantity: int, weigh:float):
        chemical = self.get_by_id(chemical_id)
        if not chemical:
            return None
        if chemical.quantity < quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient chemical quantity"
            )
        if weigh > chemical.weight:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Weighing limit exceeded"
            )
        chemical.weight -= weigh
        chemical.quantity -= quantity
        self.db.commit()
        self.db.refresh(chemical)
        return chemical

    def delete(self, chemical_id: int):
        chemical = self.get_by_id(chemical_id)
        if not chemical:
            return None
        self.db.delete(chemical)
        self.db.commit()
        return chemical
