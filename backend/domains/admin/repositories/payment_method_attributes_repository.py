from sqlalchemy.orm import Session
from shared.base import BaseRepository
from domains.admin.models.payment_methods_attributes import PaymentMethodAttributes

class PaymentMethodAttributesRepository(BaseRepository[PaymentMethodAttributes]):
    def __init__(self, db: Session):
        super().__init__(PaymentMethodAttributes, db)

    def get_by_payment_method_id(self, payment_method_id: int):
        return (
            self.db.query(self.model)
            .filter(self.model.payment_method_id == payment_method_id)
            .all()
        )