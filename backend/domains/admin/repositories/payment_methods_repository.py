from sqlalchemy.orm import Session
from shared.base import BaseRepository
from domains.admin.models.payment_methods import PaymentMethods

class PaymentMethodsRepository(BaseRepository[PaymentMethods]):
    def __init__(self, db: Session):
        super().__init__(PaymentMethods, db)