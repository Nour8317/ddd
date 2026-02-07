from sqlalchemy.orm import Session
from domains.supplier.models.component_price_history import ComponentPriceHistory
from shared.base import BaseRepository

class ComponentPriceHistoryRepository(BaseRepository[ComponentPriceHistory]):
    def __init__(self, db: Session):
        super().__init__(ComponentPriceHistory, db)
