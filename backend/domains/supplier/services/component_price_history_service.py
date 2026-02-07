from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.component_price_history_repository import ComponentPriceHistoryRepository
from domains.supplier.schemas.component_price_history import ComponentPriceHistoryCreate
from domains.supplier.models.component_price_history import ComponentPriceHistory


class ComponentPriceHistoryService:
    def __init__(self, db: Session):
        self.repo = ComponentPriceHistoryRepository(db)

    def create(self, obj_in: ComponentPriceHistoryCreate) -> ComponentPriceHistory:
        return self.repo.create(obj_in.dict())

    def get(self, id: int) -> Optional[ComponentPriceHistory]:
        return self.repo.get(id)

    def get_all(self) -> List[ComponentPriceHistory]:
        return self.repo.get_all()

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
