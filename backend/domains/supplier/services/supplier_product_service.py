from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.repositories.supplier_product_repository import SupplierProductRepository
from domains.supplier.repositories.ton_price_history_repository import TonPriceHistoryRepository
from domains.supplier.schemas.supplier_product import SupplierProductCreate, SupplierProductUpdate
from domains.supplier.models.supplier_product import SupplierProduct


class SupplierProductService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = SupplierProductRepository(db)
        self.currency_repo = SupplierCurrencyAccountRepository(db)
        self.history_repo = TonPriceHistoryRepository(db)

    def create_supplier_product(
        self,
        obj_in: SupplierProductCreate,
        user_id: int = None,
        reason: str = None
    ) -> SupplierProduct:
        data = obj_in.dict()
        account = self.currency_repo.get(data["supplier_currency_account_id"])
        if not account:
            raise HTTPException(status_code=404, detail="Supplier currency account not found")

        data["supplier_id"] = account.supplier_id

        data["price_currency"] = account.currency

        product = self.repo.create(data)

        history_entry = {
            "supplier_product_id": product.id,
            "ton_price": product.ton_price,
            "currency": product.price_currency,
            "changed_by": user_id,
            "reason": reason or "Initial creation"
        }
        self.history_repo.create(history_entry)

        return product

    def update_supplier_product(
        self,
        product_id: int,
        obj_in: SupplierProductUpdate,
        user_id: int = None,
        reason: str = None
    ) -> Optional[SupplierProduct]:
        product = self.repo.get(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Supplier product not found")

        data = obj_in.dict(exclude_unset=True)

        if "ton_price" in data and data["ton_price"] != product.ton_price:
            data["last_price_updated_at"] = datetime.utcnow()
            data["last_price_updated_by"] = user_id

            updated = self.repo.update(product_id, data)

            history_entry = {
                "supplier_product_id": updated.id,
                "ton_price": updated.ton_price,
                "currency": updated.price_currency,
                "changed_by": user_id,
                "reason": reason or "Price updated"
            }
            self.history_repo.create(history_entry)

            return updated

        return self.repo.update(product_id, data)


    def get_by_supplier_and_product(self, supplier_id: int, product_id: int) -> Optional[SupplierProduct]:
        return self.repo.get_by_supplier_and_product(supplier_id, product_id)
    
    def get_all_by_supplier(self, supplier_id: int) -> List[SupplierProduct]:
        return self.repo.get_all_by_supplier(supplier_id)
    
    def get_all_by_product(self, product_id: int) -> List[SupplierProduct]:
        return self.repo.get_all_by_product(product_id)

    def get(self, id: int) -> Optional[SupplierProduct]:
        return self.repo.get(id)

    def get_all(self) -> List[SupplierProduct]:
        return self.repo.get_all()

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
