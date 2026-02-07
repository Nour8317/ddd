from sqlalchemy.orm import Session, joinedload
from domains.supplier.models.supplier_component import SupplierComponent
from shared.base import BaseRepository

class SupplierComponentRepository(BaseRepository[SupplierComponent]):
    def __init__(self, db: Session):
        super().__init__(SupplierComponent, db)

    def get_by_account_and_component(self, account_id: int, component_id: int) -> SupplierComponent:
        return (
            self.db.query(SupplierComponent)
            .options(joinedload(SupplierComponent.component))
            .filter(
                SupplierComponent.supp_currency_account_id == account_id,
                SupplierComponent.component_id == component_id
            )
            .first()
        )

    def get_all_by_supplier(self, supplier_id: int)-> list[SupplierComponent]:
        return (
            self.db.query(SupplierComponent)
            .options(joinedload(SupplierComponent.component))
            .filter(SupplierComponent.supplier_id == supplier_id)
            .all()
        )
