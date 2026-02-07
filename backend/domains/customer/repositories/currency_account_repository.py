from sqlalchemy.orm import Session, joinedload
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.items.models.american_box import AmericanBox
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.rolls import Rolls
from shared.base import BaseRepository
from domains.customer.schemas.currency_account import CurrencyAccountOrdersOut
from domains.items.schemas.american_box import AmericanBoxOutWithSerialNumber
from domains.items.schemas.sheet_carton import SheetCartonOutWithSerialNumber
from domains.items.schemas.rolls import RollOutWithSerialNumber


class CustomerCurrencyAccountRepository(BaseRepository[CurrencyAccount]):
    def __init__(self, db: Session):
        super().__init__(CurrencyAccount, db)

    def get_all_with_accounting(self):
        return (
            self.db.query(CurrencyAccount)
            .options(joinedload(CurrencyAccount.accounting))
            .all()
        )

    def get_by_id_with_accounting(self, id: int):
        return (
            self.db.query(CurrencyAccount)
            .options(joinedload(CurrencyAccount.accounting))
            .filter(CurrencyAccount.id == id)
            .first()
        )
    
    def get_by_accounting_id(self, accounting_id: int):
        return( 
        self.db.query(CurrencyAccount)
        .options(joinedload(CurrencyAccount.accounting))
        .filter(CurrencyAccount.accounting_id == accounting_id)
        .all()
        )
    
    def get_in_progress_orders_by_currency_account_id(self, currency_account_id: int):
        account = (
            self.db.query(CurrencyAccount)
            .options(
                joinedload(CurrencyAccount.american_boxes).joinedload(AmericanBox.job_orders),
                joinedload(CurrencyAccount.sheet_cartons).joinedload(SheetCarton.job_orders),
                joinedload(CurrencyAccount.rolls).joinedload(Rolls.job_orders),
            )
            .filter(CurrencyAccount.id == currency_account_id)
            .first()
        )

        if not account:
            return None
        american_boxes = []
        for box in account.american_boxes:
            found = False
            for j in box.job_orders:
                if j.serial_number:
                    american_boxes.append(
                        AmericanBoxOutWithSerialNumber(
                            **box.__dict__,
                            serial_number=j.serial_number
                        )
                    )
                    found = True
            if not found:
                american_boxes.append(
                    AmericanBoxOutWithSerialNumber(
                        **box.__dict__,
                        serial_number=None
                    )
                )

        sheet_cartons = []
        for sheet in account.sheet_cartons:
            found = False
            for j in sheet.job_orders:
                if j.serial_number:
                    sheet_cartons.append(
                        SheetCartonOutWithSerialNumber(
                            **sheet.__dict__,
                            serial_number=j.serial_number
                        )
                    )
                    found = True
            if not found:
                sheet_cartons.append(
                    SheetCartonOutWithSerialNumber(
                        **sheet.__dict__,
                        serial_number=None
                    )
                )

        rolls = []
        for roll in account.rolls:
            found = False
            for j in roll.job_orders:
                if j.serial_number:
                    rolls.append(
                        RollOutWithSerialNumber(
                            **roll.__dict__,
                            serial_number=j.serial_number
                        )
                    )
                    found = True
            if not found:
                rolls.append(
                    RollOutWithSerialNumber(
                        **roll.__dict__,
                        serial_number=None
                    )
                )

        return CurrencyAccountOrdersOut(
            id=account.id,
            accounting_id=account.accounting_id,
            currency=account.currency,
            created_at=account.created_at,
            updated_at=account.updated_at,
            outstanding_balance=account.outstanding_balance,
            amount_paid=account.amount_paid,
            american_boxes=american_boxes,
            sheet_cartons=sheet_cartons,
            rolls=rolls
        )

    def get_by_client_id(self, client_id: int):
        return (
            self.db.query(CurrencyAccount)
            .filter(CurrencyAccount.client_id == client_id)
            .all()
        )
