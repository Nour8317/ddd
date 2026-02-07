from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from datetime import date
from uuid_utils import uuid4
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox 
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.customer.repositories.final_item_invoice_repository import FinalItemInvoiceRepository
from domains.customer.schemas.final_item_invoice import FinalItemInvoiceCreate
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.customer.models.final_item_invoice import FinalItemInvoice
from domains.storage_and_shipping.models.storage import Storage
from domains.items.models.american_box import AmericanBox
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.rolls import Rolls
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "final_item_invoices"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class FinalItemInvoiceService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = FinalItemInvoiceRepository(db)

    def generate_invoice_number(self, invoice_id: int):
        today = date.today().strftime("%Y%m%d")
        return f"INV-{today}-{invoice_id}"

    def list_invoices(self):
        return self.repo.get_all()

    def create_invoice(
            self,
            item_serial_number: str,
            tax_percentage: float | None,
            discount_percentage: float | None,
            additional_attributes: str | None,
            file: UploadFile | None,
            user_id: int
        ):
        existing_invoice = self.db.query(FinalItemInvoice).filter(FinalItemInvoice.item_serial_number == item_serial_number).first()
        if existing_invoice:
            raise HTTPException(status_code=400, detail="this item is already invoiced")
        
        if(item_serial_number.startswith("ORD-1-")):
            job_order_item = self.db.query(JobOrderAmericanBox).filter(
                JobOrderAmericanBox.serial_number == item_serial_number
            ).first()
            item = self.db.query(AmericanBox).filter(
                AmericanBox.id == job_order_item.american_box_id
            ).first()
        elif(item_serial_number.startswith("ORD-2-")):
            job_order_item = self.db.query(JobOrderSheetCarton).filter(
                JobOrderSheetCarton.serial_number == item_serial_number
            ).first()
            storage = self.db.query(Storage).filter(
                Storage.job_order_sheet_carton_id == job_order_item.id
            ).first()
            item = self.db.query(SheetCarton).filter(
                SheetCarton.id == job_order_item.sheet_carton_id
            ).first()
        elif(item_serial_number.startswith("ORD-3-")):
            job_order_item = self.db.query(JobOrderRolls).filter(
                JobOrderRolls.serial_number == item_serial_number
            ).first()
            storage = self.db.query(Storage).filter(
                Storage.job_order_rolls_id == job_order_item.id
            ).first()
            item = self.db.query(Rolls).filter(
                Rolls.id == job_order_item.roll_id
            ).first()
        else:
            raise HTTPException(404, "invalid item serial number")
        if not job_order_item:
            raise HTTPException(404, "Item not found or not stored yet")

        final_qty = job_order_item.stored_quantity
        if not final_qty or final_qty <= 0:
            raise HTTPException(400, "Final quantity not available")

        unit_price = item.cost

        base_amount = unit_price * final_qty

        tax_amount = base_amount * (tax_percentage / 100)
        discount_amount = base_amount * (discount_percentage / 100)

        total_amount = base_amount + tax_amount - discount_amount
        
        file_path = None
        filename = None

        if file:
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = f"{UPLOAD_DIR}/{filename}"

            with open(file_path, "wb") as f:
                f.write(file.file.read())

        invoice = self.repo.create({
            "item_name" : item.item_name,
            "item_serial_number": item_serial_number,
            "unit_price": unit_price,
            "final_quantity": final_qty,
            "tax_percentage": tax_percentage,
            "discount_percentage": discount_percentage,
            "file": f"final_item_invoices/{filename}" ,
            "currency_account_id": item.accounting_currency_account_id,
            "client_id": item.client_id,
            "total_amount": total_amount,
            "user_id": user_id,
            "job_order_american_box_id": job_order_item.id if item_serial_number.startswith("ORD-1-") else None,
            "job_order_sheet_carton_id": job_order_item.id if item_serial_number.startswith("ORD-2-") else None,
            "job_order_rolls_id": job_order_item.id if item_serial_number.startswith("ORD-3-") else None,
            "status": "UNPAID"
        })

        invoice_number = self.generate_invoice_number(invoice.id)
        invoice = self.repo.update(invoice.id, {"invoice_number": invoice_number})

        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == item.accounting_currency_account_id
        ).first()

        currency_acc.outstanding_balance += total_amount
        self.db.commit()

        return invoice
    

    def get_invoice(self, invoice_id: int):
        invoice = self.repo.get(invoice_id)
        if not invoice:
            raise HTTPException(404, "Invoice not found")
        return invoice
    
    def get_invoices_by_currency_account(self, currency_account_id: int):
        invioces = self.repo.get_by_currency_account(currency_account_id)
        if not invioces:
            return []
        return invioces
    

    def update_invoice(self, invoice_id: int, data):
        invoice = self.repo.get(invoice_id)
        if not invoice:
            raise HTTPException(404, "Invoice not found")

        protected = ["item_serial_number", "currency_account_id",
                    "client_id", "unit_price", "final_quantity"]
        for p in protected:
            if getattr(data, p, None) is not None:
                raise HTTPException(400, f"Field '{p}' cannot be edited")

        base_amount = invoice.unit_price * invoice.final_quantity

        tax_pct = data.tax_percentage if data.tax_percentage is not None else invoice.tax_percentage
        discount_pct = data.discount_percentage if data.discount_percentage is not None else invoice.discount_percentage

        tax_amount = base_amount * (tax_pct / 100)
        discount_amount = base_amount * (discount_pct / 100)

        new_total = base_amount + tax_amount - discount_amount
        old_total = invoice.total_amount
        difference = new_total - old_total

        updated = self.repo.update(invoice_id, {
            "tax_percentage": tax_pct,
            "discount_percentage": discount_pct,
            "notes": data.notes if data.notes is not None else invoice.notes,
            "total_amount": new_total
        })

        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == invoice.currency_account_id
        ).first()
        currency_acc.outstanding_balance += difference

        self.db.commit()

        return updated

        


    def delete_invoice(self, invoice_id: int):
        invoice = self.repo.get(invoice_id)
        if not invoice:
            raise HTTPException(404, "Invoice not found")

        if invoice.status == "PAID":
            raise HTTPException(400, "Cannot delete a fully paid invoice")

        currency_acc = self.db.query(CurrencyAccount).filter(
            CurrencyAccount.id == invoice.currency_account_id
        ).first()

        currency_acc.outstanding_balance -= invoice.total_amount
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

        self.repo.delete(invoice_id)

        self.db.commit()

        return {"message": "Invoice deleted successfully"}


    def get_invoices_by_customer(self, customer_id: int):
        invoices = self.repo.get_by_customer_id(customer_id)
        if not invoices:
            raise HTTPException(404, "No invoices found for this customer")
        return invoices