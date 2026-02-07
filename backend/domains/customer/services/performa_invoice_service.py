from datetime import datetime
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from typing import List
from domains.customer.models.performa_invoice import PerformaInvoice
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.customer.models.accounting import Accounting
from domains.customer.schemas.performa_invoice import (
    PerformaInvoiceCreate,
    PerformaInvoiceUpdate,
)
from domains.customer.repositories.performa_invoice_repository import PerformaInvoiceRepository


class PerformaInvoiceService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = PerformaInvoiceRepository(db)

    def get_all(self) -> List[PerformaInvoice]:
        return self.repo.get_all()

    def get_by_id(self, id: int) -> PerformaInvoice:
        invoice = self.repo.get(id)
        if not invoice:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Performa invoice with id {id} not found",
            )
        return invoice

    from datetime import datetime

    def create(self, data: PerformaInvoiceCreate):
        invoice_data = data.dict()

        currency_account = (
            self.db.query(CurrencyAccount)
            .options(joinedload(CurrencyAccount.accounting).joinedload(Accounting.client))
            .filter(CurrencyAccount.id == invoice_data["currency_account_id"])
            .first()
        )

        if not currency_account:
            raise HTTPException(
                status_code=400,
                detail="Currency account not found."
            )

        if not currency_account.accounting:
            raise HTTPException(
                status_code=400,
                detail="The specified currency account is not associated with any accounting record."
            )

        invoice_data["accounting_id"] = currency_account.accounting_id

        invoice = self.repo.create(invoice_data)

        today_str = datetime.now().strftime("%Y%m%d")
        invoice_code = f"INV-{today_str}-{invoice.id}"

        invoice.invoice_code = invoice_code
        self.db.commit()
        self.db.refresh(invoice)

        return {
            "invoice": invoice,
            "accounting": currency_account.accounting,
            "client_account": currency_account.accounting.client,
        }

    def get_by_currency_account_id(
        self, currency_account_id: int
        ) -> List[PerformaInvoice]:

        invoices = self.repo.get_by_currency_account_id(currency_account_id)

        if not invoices:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No performa invoices found for currency account {currency_account_id}",
            )

        return invoices
    
    def get_by_accounting_id(self, accounting_id: int) -> List[PerformaInvoice]:
        invoices = self.repo.get_by_accounting_id(accounting_id)

        if not invoices:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No performa invoices found for accounting account {accounting_id}",
            )

        return invoices

    def update(self, id: int, data: PerformaInvoiceUpdate) -> PerformaInvoice:
        invoice_data = data.dict(exclude_unset=True)
        updated_invoice = self.repo.update(id, invoice_data)
        if not updated_invoice:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Performa invoice with id {id} not found",
            )
        return updated_invoice

    def delete(self, id: int) -> bool:
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Performa invoice with id {id} not found",
            )
        return True
