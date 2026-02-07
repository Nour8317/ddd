from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.ton_price_history_repository import TonPriceHistoryRepository
from domains.supplier.schemas.ton_price_history import TonPriceHistoryCreate, TonPriceHistoryUpdate
from domains.supplier.models.ton_price_history import TonPriceHistory

class TonPriceHistoryService:
    def __init__(self, db: Session):
        self.repo = TonPriceHistoryRepository(db)

    def get(self, id: int) -> Optional[TonPriceHistory]:
        return self.repo.get(id)

    def get_all(self) -> List[TonPriceHistory]:
        return self.repo.get_all()

    def create(self, obj_in: TonPriceHistoryCreate) -> TonPriceHistory:
        return self.repo.create(obj_in.dict())

    def update(self, id: int, obj_in: TonPriceHistoryUpdate) -> Optional[TonPriceHistory]:
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
