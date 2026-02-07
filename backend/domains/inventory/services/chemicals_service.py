from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
from domains.inventory.models.chemicals import Chemicals
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount
from domains.inventory.schemas.chemicals import ChemicalsCreate, ChemicalsUpdate
from domains.inventory.repositories.chemicals_repository import ChemicalsRepository


class ChemicalsService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = ChemicalsRepository(db)

    def create(self, data: ChemicalsCreate) -> Chemicals:
        account = self.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == data.supplier_currency_account_id
        ).first()

        if not account:
            raise HTTPException(status_code=404, detail="Currency account not found")

        db_data = data.dict()
        db_data["supplier_id"] = account.supplier_id

        return self.repo.create(db_data)

    def get_all(self) -> List[Chemicals]:
        return self.repo.get_all()

    def get_by_id(self, id: int) -> Chemicals:
        row = self.repo.get_by_id(id)
        if not row:
            raise HTTPException(status_code=404, detail="Chemical not found")
        return row

    def update(self, id: int, data: ChemicalsUpdate) -> Chemicals:
        row = self.repo.update(id, data)
        if not row:
            raise HTTPException(status_code=404, detail="Chemical not found")
        return row

    def delete(self, id: int) -> dict:
        row = self.repo.delete(id)
        if not row:
            raise HTTPException(status_code=404, detail="Chemical not found")
        return {"detail": "Chemical deleted successfully"}
    
    def deduct_quantity(self, id: int, quantity: float) -> Chemicals:
        chemical = self.repo.get_by_id(id)
        if not chemical:
            raise HTTPException(status_code=404, detail="Chemical not found")

        if chemical.quantity < quantity:
            raise HTTPException(status_code=400, detail="Insufficient chemical quantity")

        chemical.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(chemical)
        return chemical


