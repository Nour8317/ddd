from domains.supplier.models.product import Product
from shared.base import BaseRepository
from sqlalchemy.orm import Session

class ProductRepository(BaseRepository[Product]):
    def __init__(self, db: Session):
        super().__init__(Product, db)

    def get_by_sku_code(self, sku_code: str) -> Product:
        return self.db.query(self.model).filter(self.model.sku_code == sku_code).first()