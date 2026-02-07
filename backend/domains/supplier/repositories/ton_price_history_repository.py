from domains.supplier.models.ton_price_history import TonPriceHistory
from shared.base import BaseRepository
from sqlalchemy.orm import Session

class TonPriceHistoryRepository(BaseRepository[TonPriceHistory]):
    def __init__(self, db: Session):
        super().__init__(TonPriceHistory, db)
