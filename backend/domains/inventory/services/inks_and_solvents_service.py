from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
from domains.inventory.models.ink_and_solvents import InksandSolvents
from domains.inventory.schemas.ink_and_solvents import InksandSolventsCreate
from domains.inventory.repositories.inks_and_solvents_repository import InksandSolventsRepository
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount  


class InksandSolventsService:
    def __init__(self, db: Session):
        self.repo = InksandSolventsRepository(db)
        self.db = db

    def create(self, data: InksandSolventsCreate) -> InksandSolvents:
        account = self.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == data.supplier_currency_account_id
        ).first()

        if not account:
            raise HTTPException(status_code=404, detail="Currency account not found")
        
        db_data = data.dict()
        db_data["supplier_id"] = account.supplier_id

        row = InksandSolvents(**db_data)
        return self.repo.create_ink_and_solvent(row)

    def get_all(self) -> List[InksandSolvents]:
        return self.repo.get_all()

    def get_by_id(self, id: int) -> InksandSolvents:
        row = self.repo.get(id)
        if not row:
            raise HTTPException(status_code=404, detail="Ink or Solvent not found")
        return row

    def update(self, id: int, data: InksandSolventsCreate) -> InksandSolvents:
        row = self.repo.get(id)
        if not row:
            raise HTTPException(status_code=404, detail="Ink or Solvent not found")

        if data.supplier_currency_account_id:
            account = self.db.query(SupplierCurrencyAccount).filter(
                SupplierCurrencyAccount.id == data.supplier_currency_account_id
            ).first()
            if not account:
                raise HTTPException(status_code=404, detail="Currency account not found")

            setattr(row, "supplier_id", account.supplier_id)

        for key, value in data.dict().items():
            setattr(row, key, value)

        self.repo.db.commit()
        self.repo.db.refresh(row)
        return row

    def delete(self, id: int) -> dict:
        row = self.repo.get(id)
        if not row:
            raise HTTPException(status_code=404, detail="Ink or Solvent not found")
        self.repo.db.delete(row)
        self.repo.db.commit()
        return {"detail": "Ink or Solvent deleted successfully"}
    
    def deduct_quantity(self, id: int, quantity: float) -> InksandSolvents:
        row = self.repo.get(id)
        if not row:
            raise HTTPException(status_code=404, detail="Ink or Solvent not found")

        if row.quantity < quantity:
            raise HTTPException(status_code=400, detail="Insufficient quantity available")

        row.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(row)
        return row
