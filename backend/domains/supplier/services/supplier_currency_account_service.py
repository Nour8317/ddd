from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.schemas.supplier_currency_account import SupplierCurrencyAccountCreate, SupplierCurrencyAccountUpdate
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount

class SupplierCurrencyAccountService:
    def __init__(self, db: Session):
        self.repo = SupplierCurrencyAccountRepository(db)

    def get(self, id: int) -> Optional[SupplierCurrencyAccount]:
        return self.repo.get(id)

    def get_all(self) -> List[SupplierCurrencyAccount]:
        return self.repo.get_all()
    
    def get_by_supp(self, supp_id:int)->list[SupplierCurrencyAccount]:
        return self.repo.get_by_supp(supp_id)

    def create(self, obj_in: SupplierCurrencyAccountCreate) -> SupplierCurrencyAccount:
        return self.repo.create(obj_in.dict())

    def update(self, id: int, obj_in: SupplierCurrencyAccountUpdate) -> Optional[SupplierCurrencyAccount]:
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
