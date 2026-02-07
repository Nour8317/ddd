import os
from pathlib import Path
from datetime import datetime
from uuid import uuid4
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.component_invoice_repository import ComponentInvoiceRepository
from domains.supplier.repositories.component_purchase_order_repository import ComponentPurchaseOrderRepository
from domains.supplier.repositories.supplier_currency_account_repository import SupplierCurrencyAccountRepository
from domains.supplier.schemas.component_invoice import ComponentInvoiceCreate
from domains.supplier.models.component_invoice import ComponentInvoice

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "component_invoices"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class ComponentInvoiceService:
    def __init__(self, db: Session):
        self.repo = ComponentInvoiceRepository(db)
        self.cpo_repo = ComponentPurchaseOrderRepository(db)
        self.supp_acc_repo = SupplierCurrencyAccountRepository(db)

    def create(self, component_purchase_order_id: int, amount: float, file: UploadFile | None):
        cpo = self.cpo_repo.get(component_purchase_order_id)
        if not cpo:
            raise HTTPException(status_code=404, detail="Component Purchase Order not found")

        file_path = None
        filename = None
        if file:
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = f"{UPLOAD_DIR}/{filename}"
            with open(file_path, "wb") as f:
                f.write(file.file.read())

        data = {
            "component_purchase_order_id": component_purchase_order_id,
            "amount": amount,
            "supplier_id": cpo.supplier_id,
            "component_id": cpo.component_id,
            "currency": cpo.currency,
            "supp_currency_account_id": cpo.supp_currency_account_id,
            "status": "Pending",
            "outstanding_balance": amount,
            "file": f"component_invoices/{filename}" 
        }

        supp_acc = self.supp_acc_repo.get(cpo.supp_currency_account_id)
        if supp_acc:
            self.supp_acc_repo.update(
                supp_acc.id,
                {
                    "total_invoice_amount": float(supp_acc.total_invoice_amount or 0) + float(amount),
                    "total_outstanding_balance": float(supp_acc.total_outstanding_balance or 0) + float(amount),
                },
            )

        created_invoice = self.repo.create_invoice(data)

        today_str = datetime.utcnow().strftime("%Y%m%d")
        updated_invoice = self.repo.update(
            created_invoice.id,
            {"invoice_number": f"INV-{today_str}-{created_invoice.id}"}
        )

        return updated_invoice
    


    def update(self, id: int, obj_in: ComponentInvoiceCreate) -> Optional[ComponentInvoice]:
        invoice = self.repo.get(id)
        if not invoice:
            raise HTTPException(status_code=404, detail="Invoice not found")
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def get(self, id: int) -> Optional[ComponentInvoice]:
        return self.repo.get(id)

    def get_all(self) -> List[ComponentInvoice]:
        return self.repo.get_all()


    def get_component_invoices_by_supplier(self, supplier_id: int):
        result = self.repo.get_invoices_by_supplier(supplier_id)
        if not result:
            return []
        return result
    
    def get_unpaid_by_supplier(self, supplier_id: int):
        result = self.repo.get_unpaid_invoices_by_supplier(supplier_id)
        if not result:
            return []
        return result
    
    def get_invoice_by_currency_account(self, currency_account_id: int):
        result = self.repo.get_by_currency_account_id(currency_account_id)
        if not result:
            return []
        return result
    
    def delete(self, id: int) -> bool:
        invoice = self.repo.get(id)
        if not invoice:
            raise HTTPException(status_code=404, detail="Invoice not found")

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

        return self.repo.delete(id)
