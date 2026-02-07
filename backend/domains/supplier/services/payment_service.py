import os
from pathlib import Path
import aiofiles
from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session
from uuid_utils import uuid4
from domains.supplier.repositories.payment_repository import PaymentRepository
from domains.supplier.repositories.invoice_repository import InvoiceRepository
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.models.Payment import Payment
from domains.admin.models.payment_methods import PaymentMethods
from domains.supplier.schemas.payment import PaymentCreate

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "payment"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
class PaymentService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = PaymentRepository(db)
        self.invoice_repo = InvoiceRepository(db)
        self.supp_acc_repo = SupplierCurrencyAccountRepository(db)
        



    def create(
        self,
        obj_in: PaymentCreate,
        file: UploadFile | None = None,
    ) -> Payment:

        invoice = self.invoice_repo.get(obj_in.invoice_id)
        if not invoice:
            raise ValueError("Invoice not found")

        if not invoice.purchase_order:
            raise ValueError("Invoice has no linked purchase order")

        payment_amount = float(obj_in.amount)
        current_balance = float(invoice.outstanding_balance)

        if payment_amount > current_balance:
            raise ValueError("Payment amount exceeds the outstanding balance")

        new_balance = current_balance - payment_amount

        status = "paid" if new_balance == 0 else "partially paid"

        self.invoice_repo.update(
            invoice.id,
            {
                "outstanding_balance": new_balance,
                "status": status,
            },
        )

        payment_method = (
            self.db.query(PaymentMethods)
            .filter(PaymentMethods.id == obj_in.payment_method_id)
            .first()
        )

        file_path = None
        filename = None
        if file:
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = f"{UPLOAD_DIR}/{filename}"

            with open(file_path, "wb") as f:
                f.write(file.file.read())


        data = {
            "invoice_id": obj_in.invoice_id,
            "amount": obj_in.amount,
            "supplier_currency_account_id": invoice.purchase_order.supplier_currency_account_id,
            "payment_method_id": obj_in.payment_method_id,
            "payment_method": payment_method.name if payment_method else None,
            "additional_fields": obj_in.additional_fields,
            "file": f"payment/{filename}",
        }

        payment = self.repo.create(data)

        supp_acc = self.supp_acc_repo.get(
            invoice.purchase_order.supplier_currency_account_id
        )
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_amount_paid": float(supp_acc.total_amount_paid or 0) + payment_amount,
                    "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) - payment_amount,
                },
            )

        return payment


    def get_by_currency_id(self, curr_id: int):
        payments = self.repo.get_by_currency_account_id(curr_id)

        if not payments:
            return []

        return payments


    def get(self, id: int):
        payment = (
            self.repo.db.query(
                Payment,
                PaymentMethods.name.label("payment_method_name"),
            )
            .join(
                PaymentMethods,
                Payment.payment_method_id == PaymentMethods.id,
                isouter=True,
            )
            .filter(Payment.id == id)
            .first()
        )

        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Payment with ID {id} not found",
            )

        payment_data = payment[0].__dict__.copy()
        payment_data["payment_method_name"] = payment[1]
        payment_data.pop("_sa_instance_state", None)

        return payment_data


    def list(self):
        return self.repo.get_all()

    def update(self, id: int, data: dict):
        old_payment = self.repo.get(id)
        if not old_payment:
            raise ValueError("Payment not found")

        updated_payment = self.repo.update(id, data)

        if "amount" in data:
            diff = float(data["amount"]) - float(old_payment.amount)

            supp_acc = self.supp_acc_repo.get(
                old_payment.supplier_currency_account_id
            )
            if supp_acc:
                self.supp_acc_repo.update(
                    supp_acc.id,
                    {
                        "total_amount_paid": float(supp_acc.total_amount_paid or 0) + diff,
                        "total_outstanding_balance": float(
                            supp_acc.total_outstanding_balance or 0
                        ) - diff,
                    },
                )

        return updated_payment

    def delete(self, id: int):
        payment = self.repo.get(id)
        if not payment:
            raise ValueError("Payment not found")
        if payment.file:
            file_path = BASE_DIR / "static" / payment.file

            try:
                if file_path.exists():
                    file_path.unlink()  
            except Exception as e:
                raise HTTPException(
                    status_code=500,
                    detail=f"Failed to delete payment file: {str(e)}"
                )
        
        self.repo.delete(id)
        

        supp_acc = self.supp_acc_repo.get(
            payment.supplier_currency_account_id
        )
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_amount_paid": float(
                        supp_acc.total_amount_paid or 0
                    ) - float(payment.amount),
                    "total_outstanding_balance": float(
                        supp_acc.total_outstanding_balance or 0
                    ) + float(payment.amount),
                },
            )

        return payment
