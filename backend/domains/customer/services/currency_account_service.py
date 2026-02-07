from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from domains.customer.repositories.currency_account_repository import CustomerCurrencyAccountRepository
from domains.customer.models.accounting import Accounting
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.items.models.american_box import AmericanBox
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.rolls import Rolls


class CurrencyAccountService:
    def __init__(self, db: Session):
        self.repo = CustomerCurrencyAccountRepository(db)

    def get_all(self):
        return self.repo.get_all_with_accounting()

    def get_by_id(self, id: int):
        account = self.repo.get_by_id_with_accounting(id)
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
        return account

    def get_by_accounting_id(self, accounting_id: int):
        accounting = self.repo.get_by_accounting_id(accounting_id)
        if not accounting:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No Currency Accounts found")
        return accounting

    def create(self, data: dict):
        accounting = self.repo.db.query(Accounting).filter_by(id=data["accounting_id"]).first()
        if not accounting:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Accounting record not found",
            )

        data["client_id"] = accounting.client_account_id

        exists = (
            self.repo.db.query(CurrencyAccount)
            .filter(
                self.repo.model.accounting_id == data["accounting_id"],
                self.repo.model.currency == data["currency"]
            )
            .first()
        )
        if exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Currency account already exists for this accounting",
            )

        return self.repo.create(data)
    
    def get_by_client_id(self, client_id: int):
        accounts = self.repo.get_by_client_id(client_id)
        if not accounts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No currency accounts found for the given client ID",
            )
        return accounts
    

    def get_in_progress_orders_by_currency_account_id(self, currency_account_id: int):
        orders = self.repo.get_in_progress_orders_by_currency_account_id(currency_account_id)
        if orders is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Currency account not found")
        return orders



    def get_currency_account_orders(self, currency_account_id: int):
        account = self.repo.get(currency_account_id)
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Currency account not found")

        american_boxes = (
            self.repo.db.query(AmericanBox)
            .filter(
                AmericanBox.accounting_currency_account_id == currency_account_id
                # AmericanBox.status == "in_progress"
            )
            .all()
        )

        sheet_cartons = (
            self.repo.db.query(SheetCarton)
            .filter(
                SheetCarton.accounting_currency_account_id == currency_account_id
                # SheetCarton.status == "in_progress"
            )
            .all()
        )

        rolls = (
            self.repo.db.query(Rolls)
            .filter(
                Rolls.accounting_currency_account_id == currency_account_id
                # Rolls.status == "in_progress"
            )
            .all()
        )

        return {
            "american_boxes": american_boxes,
            "sheet_cartons": sheet_cartons,
            "rolls": rolls
        }

    def update(self, id: int, data: dict):
        account = self.repo.get(id)
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
        return self.repo.update(id, data)

    def delete(self, id: int):
        success = self.repo.delete(id)
        if not success:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
        return {"detail": "Account deleted successfully"}
