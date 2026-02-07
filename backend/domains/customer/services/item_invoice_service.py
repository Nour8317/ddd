from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from domains.customer.repositories.item_invoice_repository import ItemInvoiceRepository


class ItemInvoiceService:
    def __init__(self, db: Session):
        self.repo = ItemInvoiceRepository(db)

    def create_invoice(self, data: dict):
        if not data.get("currency_account_id"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Currency account is required."
            )
        return self.repo.create_invoice(data)

    def get_all_invoices(self):
        return self.repo.get_all_with_relations()
    
    def get_all_items_with_job_orders(self):
        return self.repo.get_all_items_with_job_orders()


    def get_invoice_by_id(self, invoice_id: int):
        return self.repo.get_by_id_with_relations(invoice_id)


    def update_invoice(self, invoice_id: int, data: dict):
        updated_invoice = self.repo.update_invoice(invoice_id, data)
        if not updated_invoice:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Invoice with ID {invoice_id} not found."
            )
        return updated_invoice

    def delete_invoice(self, invoice_id: int):
        deleted = self.repo.delete_invoice(invoice_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Invoice with ID {invoice_id} not found."
            )
        return {"detail": f"Invoice {invoice_id} deleted successfully"}