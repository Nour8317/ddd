from datetime import datetime
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from domains.supplier.repositories.supplier_component_repository import SupplierComponentRepository
from domains.supplier.repositories.component_price_history_repository import ComponentPriceHistoryRepository
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.schemas.supplier_component import SupplierComponentCreate
from domains.supplier.models.supplier_component import SupplierComponent

class SupplierComponentService:
    def __init__(self, db: Session):
        self.repo = SupplierComponentRepository(db)
        self.currency_repo = SupplierCurrencyAccountRepository(db)
        self.history_repo = ComponentPriceHistoryRepository(db)
        self.db = db


    def create_supplier_component(
        self,
        obj_in: SupplierComponentCreate,
        user_id: Optional[int] = None,
        reason: Optional[str] = None
    ) -> SupplierComponent:
        data = obj_in.dict()
        account = self.currency_repo.get(data["supp_currency_account_id"])
        if not account:
            raise HTTPException(status_code=404, detail="Supplier currency account not found")

        data["supplier_id"] = account.supplier_id
        data["currency"] = account.currency

        try:
            comp = self.repo.create(data)
        except SQLAlchemyError as e:
            self.db.rollback()
            raise HTTPException(status_code=400, detail=str(e))

        try:
            self.history_repo.create({
                "supplier_component_id": comp.id,
                "unit": comp.unit,
                "price": comp.price,
                "currency": comp.currency,
                "changed_by": user_id,
                "changed_at": datetime.utcnow(),
                "reason": reason or "Initial creation"
            })
        except Exception:
            self.db.rollback()
            raise HTTPException(status_code=500, detail="Failed to create initial price history")
        return comp

    def update_supplier_component(
        self,
        comp_id: int,
        obj_in: SupplierComponentCreate,
        user_id: Optional[int] = None,
        reason: Optional[str] = None
    ) -> Optional[SupplierComponent]:
        component = self.repo.get(comp_id)
        if not component:
            raise HTTPException(status_code=404, detail="Supplier component not found")

        data = obj_in.dict(exclude_unset=True)
        price_changed = "price" in data and data["price"] != component.price

        if price_changed:
            data["last_price_updated_at"] = datetime.utcnow()
            data["last_price_updated_by"] = user_id

        try:
            updated = self.repo.update(comp_id, data)
        except SQLAlchemyError as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=str(e))

        if price_changed:
            try:
                self.history_repo.create({
                    "supplier_component_id": updated.id,
                    "unit": updated.unit,
                    "price": updated.price,
                    "currency": updated.currency,
                    "changed_by": user_id,
                    "changed_at": datetime.utcnow(),
                    "reason": reason or "Price updated"
                })
            except Exception:
                self.db.rollback()
                raise HTTPException(status_code=500, detail="Failed to create price history after update")

        return updated

    def get(self, id: int) -> Optional[SupplierComponent]:
        return self.repo.get(id)

    def get_all(self) -> List[SupplierComponent]:
        return self.repo.get_all()

    def get_all_by_supplier(self, supplier_id: int) -> List[SupplierComponent]:
        return self.repo.get_all_by_supplier(supplier_id)

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
