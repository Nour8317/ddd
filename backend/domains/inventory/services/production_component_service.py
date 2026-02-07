from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from typing import List
from domains.inventory.schemas.production_components import ProductionComponentOut
from domains.inventory.repositories.production_component_repository import ProductionComponentRepository

class ProductionComponentService:
    def __init__(self, db: Session):
        self.repo = ProductionComponentRepository(db)

    def get_all(self) -> List[ProductionComponentOut]:
        components = self.repo.get_all()
        return [ProductionComponentOut.from_orm(c) for c in components]

    def get_by_component(self, component: str) -> List[ProductionComponentOut]:
        components = self.repo.get_by_component(component)
        if not components:
            raise HTTPException(status_code=404, detail="No matching rows found.")
        return [ProductionComponentOut.from_orm(c) for c in components]

    def deduct_by_component(self, id: int, quantity:int, weight:float) -> ProductionComponentOut:
        row = self.repo.get(id)
        if not row:
            raise HTTPException(status_code=404, detail="No matching row found.")

        if row.quantity < quantity or row.weight < weight:
            raise HTTPException(
                status_code=400,
                detail=f"Not enough stock to deduct. "
                       f"Available quantity: {row.quantity}, weight: {row.weight}"
            )

        row.quantity -= quantity
        row.weight -= weight
        row.updated_at = datetime.utcnow()

        updated_row = self.repo.save(row)

        return ProductionComponentOut.from_orm(updated_row)
