from sqlalchemy.orm import Session
from domains.supplier.models.component import Component
from shared.base import BaseRepository

class ComponentRepository(BaseRepository[Component]):
    def __init__(self, db: Session):
        super().__init__(Component, db)
    
    def get_by_sku_code(self, sku_code: str) -> Component | None:
        return self.db.query(self.model).filter(self.model.sku_code == sku_code).first()