from sqlalchemy.orm import Session, joinedload
from domains.supplier.models.component_payment import ComponentPayment
from shared.base import BaseRepository

class ComponentPaymentRepository(BaseRepository[ComponentPayment]):
    def __init__(self, db: Session):
        super().__init__(ComponentPayment, db)


    def get_by_currency_account_id(self, curr_id: int):
        return (
            self.db.query(ComponentPayment)
            .options(joinedload(ComponentPayment.invoice))
            .filter(
                ComponentPayment.supp_currency_account_id == curr_id
            )
            .all()
        ) 
