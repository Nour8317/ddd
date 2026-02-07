from fastapi import HTTPException
from sqlalchemy.orm import Session
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount
from domains.inventory.repositories.packaging_repository import PackagingRepository
from domains.inventory.schemas.packaging import PackagingCreate

class PackagingService:
    def __init__(self, db: Session):
        self.repo = PackagingRepository(db)

    def create_packaging(self, packaging_data: PackagingCreate):
        account = self.repo.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == packaging_data.supplier_currency_account_id
        ).first()

        if not account:
            raise HTTPException(status_code=404, detail="Supplier currency account not found")

        data = packaging_data.dict()

        data["supplier_id"] = account.supplier_id

        return self.repo.create_packaging(data)

    def get_all_packaging(self):
        return self.repo.get_all()

    def get_packaging(self, packaging_id: int):
        return self.repo.get(packaging_id)

    def update_packaging(self, packaging_id: int, updated_data: PackagingCreate):
        return self.repo.update(packaging_id, updated_data.dict())

    def delete_packaging(self, packaging_id: int):
        return self.repo.delete(packaging_id)

    def deduct_packaging_quantity(self, packaging_id: int, quantity: int):
        packaging = self.repo.get(packaging_id)
        if not packaging:
            raise HTTPException(status_code=404, detail="Packaging not found")

        if packaging.quantity < quantity:
            raise HTTPException(status_code=400, detail="Insufficient packaging quantity")

        packaging.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(packaging)
        return packaging