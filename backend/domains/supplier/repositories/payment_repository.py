from shared.base import BaseRepository
from domains.supplier.models.Payment import Payment
from sqlalchemy.orm import joinedload

class PaymentRepository(BaseRepository[Payment]):
    def __init__(self, db):
        super().__init__(Payment, db)

    def get_by_currency_account_id(self, curr_id: int):
        return (
            self.db.query(Payment)
            .options(joinedload(Payment.invoice))
            .filter(
                Payment.supplier_currency_account_id == curr_id
            )
            .all()
        ) 


