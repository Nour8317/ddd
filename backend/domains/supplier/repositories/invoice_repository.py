from shared.base import BaseRepository
from domains.supplier.models.invoice import Invoice
from sqlalchemy.orm import joinedload
from domains.supplier.models.purchase_order import PurchaseOrder
from domains.supplier.schemas.invoice import InvoiceRead
from domains.supplier.models.goods_received_note import GoodsReceivedNote
from domains.supplier.schemas.goods_received_note import GoodsReceivedNoteResponse
from domains.supplier.schemas.product import ProductResponse
from domains.supplier.schemas.supplier_product import SupplierProductResponse


class InvoiceRepository(BaseRepository[Invoice]):
    def __init__(self, db):
        super().__init__(Invoice, db)

    
    def get_invoice_with_files(self, invoice_id: int):
        invoice = (
            self.db.query(Invoice)
            .options(
                joinedload(Invoice.files),
                joinedload(Invoice.purchase_order)
                    .joinedload(PurchaseOrder.product),
                joinedload(Invoice.purchase_order)
                    .joinedload(PurchaseOrder.goods_received_notes)
                    .joinedload(GoodsReceivedNote.product),
                joinedload(Invoice.purchase_order)
                    .joinedload(PurchaseOrder.supplier_product),
            )
            .filter(Invoice.id == invoice_id)
            .first()
        )

        if not invoice:
            return None

        product = ProductResponse.model_validate(invoice.purchase_order.product) if invoice.purchase_order and invoice.purchase_order.product else None
        supplier_product = SupplierProductResponse.model_validate(invoice.purchase_order.supplier_product) if invoice.purchase_order and invoice.purchase_order.supplier_product else None

        goods_received_notes = [
            GoodsReceivedNoteResponse.model_validate({
                **grn.__dict__,
                "product": ProductResponse.model_validate(grn.product) if grn.product else None,
                "purchase_order": None 
            })
            for grn in invoice.purchase_order.goods_received_notes
        ] if invoice.purchase_order else []

        return InvoiceRead.model_validate({
            **invoice.__dict__,
            "product": product,
            "supplier_product": supplier_product,
            "goods_received_notes": goods_received_notes,
        })      


    def get_unpaid_invoices_by_supplier(self, supp_id: int):
        return (
            self.db.query(Invoice)
            .filter(
                Invoice.supplier_id == supp_id,
                Invoice.status != "paid"
            )
            .all()
        )
    def get_by_currency_account_id(self, curr_id: int):
        return (
            self.db.query(Invoice)
            .options(
            joinedload(Invoice.files),
            # joinedload(Invoice.purchase_order)
            # .joinedload(PurchaseOrder.product)
            )
            .filter(
                Invoice.supp_currency_account_id == curr_id
            )
            .all()
        )

