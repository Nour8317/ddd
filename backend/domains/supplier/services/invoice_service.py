from typing import List, Optional
from decimal import Decimal
from pathlib import Path
from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session
from domains.supplier.repositories.invoice_repository import InvoiceRepository
from domains.supplier.repositories.purchase_order_repository import PurchaseOrderRepository
from domains.supplier.models.invoice import Invoice
from domains.supplier.schemas.invoice import InvoiceCreate
import uuid
from datetime import datetime
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.models.invoice_file import InvoiceFile
import shutil

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "invoices"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class InvoiceService:
    def __init__(self, db: Session):
        self.repo = InvoiceRepository(db)
        self.po_repo = PurchaseOrderRepository(db)
        self.supp_acc_repo = SupplierCurrencyAccountRepository(db)

    def create(self, obj_in: InvoiceCreate, files: Optional[List[UploadFile]] = None) -> Invoice:
        po = self.po_repo.get_received_purchase_orders(obj_in.purchase_order_id)
        if not po:  
            raise HTTPException(status_code=400, detail="Purchase order not found or not received")

        if obj_in.amount < 0:
            raise HTTPException(status_code=400, detail="Outstanding balance cannot be negative")

        data = {
            "purchase_order_id": obj_in.purchase_order_id,
            "amount": obj_in.amount,
            "supplier_id": po.supplier_id,
            "currency": po.currency,
            "supp_currency_account_id": po.supplier_currency_account_id,
            "outstanding_balance": obj_in.amount,
            "invoice_number": f"INV-{datetime.utcnow().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}",
            "status": "pending",
            "invoice_date": obj_in.invoice_date,
        }

        invoice = self.repo.create(data)
        self.po_repo.update(po.id, {"status": "Invoiced"})

        supp_acc = self.supp_acc_repo.get(po.supplier_currency_account_id)
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_invoice_amount": float(supp_acc.total_invoice_amount or 0) + float(obj_in.amount),
                    "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) + float(obj_in.amount),
                },
            )

        if files:
            for file in files:
                if not file or not file.filename:
                    continue

                unique_suffix = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
                file_name = f"invoice_{invoice.id}_{unique_suffix}_{file.filename}"
                file_path = UPLOAD_DIR / file_name

                with open(file_path, "wb") as buffer:
                    shutil.copyfileobj(file.file, buffer)

                invoice_file = InvoiceFile(
                    invoice_id=invoice.id,
                    file_path=f"invoices/{file_name}",  
                    uploaded_at=datetime.utcnow(),
                )
                self.repo.db.add(invoice_file)

        self.repo.db.commit()
        self.repo.db.refresh(invoice)

        return invoice



    def get(self, id: int) -> Invoice:
        invoice = self.repo.get_invoice_with_files(id)
        if not invoice:
            raise HTTPException(
                status_code=404, detail=f"Invoice with ID {id} not found"
            )
        return invoice

    def get_invoices_by_supplier(self, supplier_id: int):
            invoices = self.repo.get_invoices_by_supplier(supplier_id)
            if not invoices:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"No invoices found for supplier ID {supplier_id}"
                )
            return invoices

    def get_unpaid_invoices_by_supplier(self, supplier_id: int):
        invoices = self.repo.get_unpaid_invoices_by_supplier(supplier_id)
        if not invoices:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No pending invoices found for supplier ID {supplier_id}"
            )
        return invoices
    
    def get_by_currency_id(self, curr_id: int):
        invoices = self.repo.get_by_currency_account_id(curr_id)
        if not invoices:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No invoices found for currenct ID {curr_id}"
            )
        return invoices

    def get_pending_invoices_by_supplier(self, supplier_id: int):
        return self.repo.get_pending_invoices_by_supplier(supplier_id)

    def list(self):
        return self.repo.get_all()

    def update(self, id: int, data: dict):
        old_invoice = self.repo.get(id)
        if not old_invoice:
            raise ValueError("Invoice not found")

        updated_invoice = self.repo.update(id, data)

        if "amount" in data:
            diff = float(data["amount"]) - float(old_invoice.amount)
            supp_acc = self.supp_acc_repo.get(old_invoice.supp_currency_account_id)
            if supp_acc:
                self.supp_acc_repo.update(
                    supp_acc.id,
                    {
                        "total_invoice_amount": float(supp_acc.total_invoice_amount or 0) + diff,
                        "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) + diff,
                    },
                )
        return updated_invoice

    def delete(self, id: int):
        invoice = self.repo.get(id)
        if not invoice:
            raise ValueError("Invoice not found")

        if invoice.file:
            file_path = BASE_DIR / "static" / invoice.file

            try:
                if file_path.exists():
                    file_path.unlink()  
            except Exception as e:
                raise HTTPException(
                    status_code=500,
                    detail=f"Failed to delete invoice file: {str(e)}"
                )
        self.repo.delete(id)

        supp_acc = self.supp_acc_repo.get(invoice.supp_currency_account_id)
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_invoice_amount": float(supp_acc.total_invoice_amount or 0) - float(invoice.amount),
                    "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) - float(invoice.outstanding_balance),
                },
            )
        return invoice

    def upload_files(self, invoice_id: int, file_paths: List[str]):
        invoice = self.repo.get(invoice_id)
        if not invoice:
            raise HTTPException(
                status_code=404, detail=f"Invoice with ID {invoice_id} not found"
            )

        files = []
        for file_path in file_paths:
            file_data = {
                "invoice_id": invoice_id,
                "file_path": file_path,
                "uploaded_at": datetime.utcnow(),
            }
            file = self.repo.db.add(InvoiceFile(**file_data))
            files.append(file)

        self.repo.db.commit()
        return files
