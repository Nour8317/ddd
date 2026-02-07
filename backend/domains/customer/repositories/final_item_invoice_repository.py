from shared.base import BaseRepository
from domains.customer.models.final_item_invoice import FinalItemInvoice
from sqlalchemy.orm import Session
from domains.customer.models.currency_accounts import CurrencyAccount

class FinalItemInvoiceRepository(BaseRepository[FinalItemInvoice]):
    def __init__(self, db: Session):
        super().__init__(FinalItemInvoice, db)

    def get_by_currency_account(self, currency_account_id: int):
        return self.db.query(FinalItemInvoice).filter(
            FinalItemInvoice.currency_account_id == currency_account_id
        ).all()
    
    def get_by_customer_id(self, customer_id: int):
        return (
            self.db.query(FinalItemInvoice)
            .join(
                CurrencyAccount,
                FinalItemInvoice.currency_account_id == CurrencyAccount.id
            )
            .filter(CurrencyAccount.accounting_id == customer_id)
            .all()
        )
