from domains.items.models.order_steps import OrderStep
from shared.base import BaseRepository
from sqlalchemy.orm import Session

class OrderStepRepository(BaseRepository[OrderStep]):
    def __init__(self, db: Session):
        super().__init__(OrderStep, db)
