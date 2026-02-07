import os
from pathlib import Path
from datetime import datetime
from uuid import uuid4
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.models.component_payment import ComponentPayment
from domains.supplier.schemas.component_payment import ComponentPaymentUpdate
from domains.supplier.repositories.component_payment_repository import ComponentPaymentRepository
from domains.supplier.repositories.component_invoice_repository import ComponentInvoiceRepository
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository


BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "component_payments"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class ComponentPaymentService:
    def __init__(self, db: Session):
        self.repo = ComponentPaymentRepository(db)
        self.component_invoice_repo = ComponentInvoiceRepository(db)
        self.supp_acc_repo = SupplierCurrencyAccountRepository(db)


    def create(self, component_invoice_id: int, amount: float, file: UploadFile | None):
        invoice = self.component_invoice_repo.get(component_invoice_id)
        if not invoice:
            raise ValueError("Component Invoice not found")

        if not invoice.purchase_order:
            raise ValueError("Invoice has no linked purchase order")

        payment_amount = float(amount)
        current_balance = float(invoice.outstanding_balance or 0)
        if payment_amount > current_balance:
            raise ValueError("Payment amount exceeds the outstanding balance")

        new_balance = current_balance - payment_amount
        invoice.outstanding_balance = new_balance

        if new_balance == 0:
            self.component_invoice_repo.update(invoice.id, {"status": "Paid"})
        elif new_balance > 0:
            self.component_invoice_repo.update(invoice.id, {"status": "Partially Paid"})
        self.component_invoice_repo.update(invoice.id, {"outstanding_balance": new_balance})

        file_path = None
        filename = None

        if file:
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = f"{UPLOAD_DIR}/{filename}"
            with open(file_path, "wb") as f:
                f.write(file.file.read())

        data = {
            "component_invoice_id": component_invoice_id,
            "amount": amount,
            "supplier_id": invoice.supplier_id,
            "currency": invoice.currency,
            "supp_currency_account_id": invoice.supp_currency_account_id,
            "created_at": datetime.utcnow(),
            "file": f"component_payments/{filename}" 
        }

        payment = self.repo.create(data)

        supp_acc = self.supp_acc_repo.get(invoice.purchase_order.supp_currency_account_id)
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_amount_paid": float(supp_acc.total_amount_paid or 0) + payment_amount,
                    "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) - payment_amount,
                },
            )

        return payment


    def get(self, id: int) -> Optional[ComponentPayment]:
        return self.repo.get(id)

    def get_all(self) -> List[ComponentPayment]:
        return self.repo.get_all()

    def get_by_currency(self, currency_id:int):
        result = self.repo.get_by_currency_account_id(currency_id)
        if not result:
            return []
        return result

    def update(
        self,
        payment_id: int,
        obj_in: ComponentPaymentUpdate
    ) -> ComponentPayment:

        payment = self.repo.get(payment_id)
        if not payment:
            raise ValueError("Payment not found")

        invoice = self.component_invoice_repo.get(payment.component_invoice_id)
        if not invoice:
            raise ValueError("Component Invoice not found")

        if not invoice.purchase_order:
            raise ValueError("Invoice has no linked purchase order")

        old_amount = float(payment.amount)
        new_amount = float(obj_in.amount)

        if new_amount <= 0:
            raise ValueError("Payment amount must be greater than zero")

        current_balance = float(invoice.outstanding_balance or 0)
        restored_balance = current_balance + old_amount

        if new_amount > restored_balance:
            raise ValueError("Payment amount exceeds the outstanding balance")

        new_balance = restored_balance - new_amount

        if new_balance == 0:
            new_status = "Paid"
        else:
            new_status = "Partially Paid"

        self.component_invoice_repo.update(
            invoice.id,
            {
                "outstanding_balance": new_balance,
                "status": new_status,
            },
        )

        updated_payment = self.repo.update(
            payment.id,
            {
                "amount": new_amount,
                "updated_at": datetime.utcnow(),
            },
        )

        supp_acc = self.supp_acc_repo.get(
            invoice.purchase_order.supp_currency_account_id
        )
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_amount_paid":
                        float(supp_acc.total_amount_paid or 0)
                        - old_amount
                        + new_amount,
                    "total_outstanding_balance":
                        float(supp_acc.total_outstanding_balance or 0)
                        + old_amount
                        - new_amount,
                },
            )

        return updated_payment

    def delete(self, id: int) -> bool:
        payment = self.repo.get(id)
        if not payment:
            raise HTTPException(status_code=404, detail="payment not found")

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

        return self.repo.delete(id)
    

