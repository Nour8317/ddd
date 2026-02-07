from domains.supplier.models.supplier_product import SupplierProduct
from shared.base import BaseRepository
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload

class SupplierProductRepository(BaseRepository[SupplierProduct]):
    def __init__(self, db: Session):
        super().__init__(SupplierProduct, db)

    def get_by_supplier_and_product(self, supplier_id: int, product_id: int) -> SupplierProduct:
        return (
            self.db.query(SupplierProduct)
            .options(joinedload(SupplierProduct.product))  
            .filter(
                SupplierProduct.supplier_id == supplier_id,
                SupplierProduct.product_id == product_id
            )
            .first()
        )

    def get_all_by_supplier(self, supplier_id: int) -> list[SupplierProduct]:
        return (
            self.db.query(SupplierProduct)
            .options(joinedload(SupplierProduct.product))
            .filter(SupplierProduct.supplier_id == supplier_id)
            .all()
        )

    def get_all_by_product(self, product_id: int) -> list[SupplierProduct]:
        return (
            self.db.query(SupplierProduct)
            .options(joinedload(SupplierProduct.product))
            .filter(SupplierProduct.product_id == product_id)
            .all()
        )