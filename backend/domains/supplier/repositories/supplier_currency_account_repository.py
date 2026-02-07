from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount
from shared.base import BaseRepository
from sqlalchemy.orm import Session

class SupplierCurrencyAccountRepository(BaseRepository[SupplierCurrencyAccount]):
    def __init__(self, db: Session):
        super().__init__(SupplierCurrencyAccount, db)

    def get_by_supp(self, supp_id:int)->list[SupplierCurrencyAccount]:
        return (self.db.query(SupplierCurrencyAccount).filter(SupplierCurrencyAccount.supplier_id == supp_id).all())
