from typing import List
from domains.customer.models.performa_invoice import PerformaInvoice
from shared.base import BaseRepository
from sqlalchemy.orm import Session
from domains.customer.models.currency_accounts import CurrencyAccount

class PerformaInvoiceRepository(BaseRepository[PerformaInvoice]):
    def __init__(self, db: Session):
        super().__init__(PerformaInvoice, db)

    def create(self, obj: dict) -> PerformaInvoice:
        quantity = obj.get("quantity")
        unit_price = obj.get("unit_price")

        if quantity is not None and unit_price is not None:
            obj["total_price"] = quantity * unit_price

        return super().create(obj)

    def update(self, id: int, obj: dict) -> PerformaInvoice:
        db_obj = self.get(id)
        if not db_obj:
            return None

        for key, value in obj.items():
            setattr(db_obj, key, value)

        quantity = obj.get("quantity", db_obj.quantity)
        unit_price = obj.get("unit_price", db_obj.unit_price)
        if quantity is not None and unit_price is not None:
            db_obj.total_price = quantity * unit_price

        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_currency_account_id(self, currency_account_id: int) -> List[PerformaInvoice]:
        return (
            self.db.query(PerformaInvoice)
            .filter(PerformaInvoice.currency_account_id == currency_account_id)
            .all()
        )
    
    def get_by_accounting_id(self, accounting_id: int) -> List[PerformaInvoice]:
        return (
            self.db.query(PerformaInvoice)
            .join(
                CurrencyAccount,
                PerformaInvoice.currency_account_id == CurrencyAccount.id
            )
            .filter(CurrencyAccount.accounting_id == accounting_id)
            .all()
        )