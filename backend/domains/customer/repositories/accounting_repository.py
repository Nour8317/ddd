from sqlalchemy.orm import Session, joinedload
from domains.customer.models.accounting import Accounting
from shared.base import BaseRepository


class AccountingRepository(BaseRepository[Accounting]):
    def __init__(self, db: Session):
        super().__init__(Accounting, db)


    def get_all_with_client(self):
        return (
            self.db.query(Accounting)
            .options(joinedload(Accounting.client)) 
            .all()
        )

    def get_by_id_with_client(self, accounting_id: int):
        return (
            self.db.query(Accounting)
            .options(joinedload(Accounting.client))
            .filter(Accounting.id == accounting_id)
            .first()
        )
    
    def get_by_client_account_id(self, client_account_id: int):
        return (
            self.db.query(Accounting)
            .filter(Accounting.client_account_id == client_account_id)
            .first()
        )
