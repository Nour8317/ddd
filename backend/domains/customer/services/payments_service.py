import os
from uuid import uuid4
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from domains.customer.repositories.payments_repository import PaymentRepository
from domains.customer.models.final_item_invoice import FinalItemInvoice
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.customer.models.payments import FinalPayment
from domains.customer.schemas.payments import PaymentCreate
from domains.admin.models.payment_methods import PaymentMethods
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "final_item_payments"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class PaymentService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = PaymentRepository(db)

    def make_payment(
        self,
        invoice_number: int,
        payment_amount: float,
        payment_method_id: int | None,
        notes: str | None,
        additional_fields: str | None,
        file: UploadFile | None
    ):

        invoice = self.db.query(FinalItemInvoice).filter(
            FinalItemInvoice.id == invoice_number
        ).first()

        if not invoice:
            raise HTTPException(404, "Invoice not found")

        remaining = invoice.total_amount - (invoice.amount_paid or 0)

        if payment_amount <= 0:
            raise HTTPException(400, "Payment amount must be greater than zero")

        if payment_amount > remaining:
            raise HTTPException(400, f"Payment exceeds the invoice amount ({invoice.total_amount})")

        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == invoice.currency_account_id
        ).first()
        payment_method = self.db.query(PaymentMethods).filter(PaymentMethods.id == payment_method_id).first()

        if not currency_acc:
            raise HTTPException(404, "Currency account not found")

        file_path = None
        filename = None

        if file:
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = f"{UPLOAD_DIR}/{filename}"

            with open(file_path, "wb") as f:
                f.write(file.file.read())

        payment = FinalPayment(
            invoice_id=invoice.id,
            payment_amount=payment_amount,
            payment_method_id=payment_method_id,
            currency_account_id=currency_acc.id,
            payment_method = payment_method.name if payment_method else None,
            notes = notes,
            file = f"final_item_payments/{filename}",
            additional_feilds = additional_fields,
        )

        self.db.add(payment)
        currency_acc.amount_paid += payment_amount

        invoice.amount_paid = (invoice.amount_paid or 0) + payment_amount

        if invoice.amount_paid == invoice.total_amount:
            invoice.status = "PAID"
        elif invoice.amount_paid > 0:
            invoice.status = "PARTIALLY_PAID"
        else:
            invoice.status = "UNPAID"

        currency_acc.outstanding_balance -= payment_amount

        self.db.commit()
        self.db.refresh(invoice)

        return {
            "payment_id": payment.id,
            "message": "Payment recorded successfully",
            "invoice_number": invoice.invoice_number,
            "invoice_total_amount": invoice.total_amount,
            "invoice_paid_amount": invoice.amount_paid,
            "invoice_remaining_amount": invoice.total_amount - invoice.amount_paid,
            "payment_method_id": payment_method_id,
            "invoice_status": invoice.status,
        }

    def update_payment(self, payment_id: int, data: PaymentCreate):
        payment = self.db.query(FinalPayment).filter(FinalPayment.id == payment_id).first()
        if not payment:
            raise HTTPException(404, "Payment not found")

        invoice = self.db.query(FinalItemInvoice).filter(FinalItemInvoice.id == payment.invoice_id).first()
        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == payment.currency_account_id
        ).first()

        old_amount = payment.payment_amount
        new_amount = data.payment_amount
        diff = new_amount - old_amount   

        remaining_before = invoice.total_amount - (invoice.amount_paid or 0) + old_amount

        if new_amount <= 0:
            raise HTTPException(400, "Payment amount must be greater than zero")

        if new_amount > remaining_before:
            raise HTTPException(400, "Updated payment cannot exceed remaining invoice balance")
        payment.payment_amount = new_amount
        payment.payment_method_id = data.payment_method_id
        payment.notes = data.notes
        invoice.amount_paid += diff
        if invoice.amount_paid == 0:
            invoice.status = "UNPAID"
        elif invoice.amount_paid < invoice.total_amount:
            invoice.status = "PARTIALLY_PAID"
        else:
            invoice.status = "PAID"
        currency_acc.outstanding_balance -= diff
        self.db.commit()
        self.db.refresh(payment)
        return {"message": "Payment updated successfully"}

    def delete_payment(self, pid: int):
        payment = self.db.query(FinalPayment).filter(FinalPayment.id == pid).first()
        if not payment:
            raise HTTPException(404, "Payment not found")

        invoice = payment.invoice
        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == payment.currency_account_id
        ).first()

        invoice.amount_paid -= payment.payment_amount
        if invoice.amount_paid < 0:
            invoice.amount_paid = 0

        if invoice.amount_paid == 0:
            invoice.status = "UNPAID"
        elif invoice.amount_paid < invoice.total_amount:
            invoice.status = "PARTIALLY_PAID"
        else:
            invoice.status = "PAID"

        currency_acc.outstanding_balance += payment.payment_amount

        self.db.delete(payment)
        self.db.commit()

        return {"message": "Payment deleted and all balances restored successfully"}


    def get_payment(self, pid: int):
        payment = self.repo.get(pid)
        if not payment:
            raise HTTPException(404, "Payment not found")
        return payment


    def get_payments_by_invoice(self, invoice_id: int):
        payments = self.repo.get_payments_by_invoice(invoice_id)
        if not payments:
            # raise HTTPException(404, "No payments found for the given invoice")
            return []
        return payments
    
    def get_payments_by_currency_account(self, currency_account_id: int):
        payments = self.repo.get_payments_by_currency_account(currency_account_id)
        if not payments:
            return []
        return payments

    
    def list_payments(self):
        payments = self.repo.get_all_payments()
        if not payments:
            raise HTTPException(404, "No payments found")
        return payments
