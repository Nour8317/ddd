from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from datetime import datetime
from domains.customer.models.item_invoice import ItemInvoice
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.items.models.american_box import AmericanBox
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.rolls import Rolls
from shared.base import BaseRepository


class ItemInvoiceRepository(BaseRepository[ItemInvoice]):
    def __init__(self, db: Session):
        super().__init__(ItemInvoice, db)


    def create_invoice(self, data: dict):
        job_order_ab_id = data.get("job_order_american_box_id")
        job_order_sc_id = data.get("job_order_sheet_carton_id")
        job_order_roll_id = data.get("job_order_rolls_id")

        if not any([job_order_ab_id, job_order_sc_id, job_order_roll_id]):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="One of the job order item IDs must be provided."
            )

        total_price = None

        if job_order_ab_id:
            junction = self.db.query(JobOrderAmericanBox).filter_by(id=job_order_ab_id).first()
            if not junction:
                raise HTTPException(status_code=404, detail="Job order American box not found")
            item = self.db.query(AmericanBox).filter_by(id=junction.american_box_id).first()
            total_price = (item.cost or 0) * (junction.quantity or 0)

        elif job_order_sc_id:
            junction = self.db.query(JobOrderSheetCarton).filter_by(id=job_order_sc_id).first()
            if not junction:
                raise HTTPException(status_code=404, detail="Job order sheet carton not found")
            item = self.db.query(SheetCarton).filter_by(id=junction.sheet_carton_id).first()
            total_price = (item.cost or 0) * (junction.quantity or 0)

        elif job_order_roll_id:
            junction = self.db.query(JobOrderRolls).filter_by(id=job_order_roll_id).first()
            if not junction:
                raise HTTPException(status_code=404, detail="Job order roll not found")
            item = self.db.query(Rolls).filter_by(id=junction.roll_id).first()
            total_price = (item.cost or 0) * (junction.quantity or 0)


        current_time = datetime.now().strftime("%Y%m%d%H%M%S")
        invoice_number = f"INV-{current_time}"

        invoice_data = {
            **data,
            "total_price": total_price,
            "invoice_number": invoice_number
        }

        invoice = ItemInvoice(**invoice_data)
        self.db.add(invoice)
        self.db.commit()
        self.db.refresh(invoice)

        invoice.invoice_number = f"{invoice.invoice_number}-{invoice.id}"
        self.db.commit()

        return invoice


    def get_all_with_relations(self):
        return (
            self.db.query(ItemInvoice)
            .options(
                joinedload(ItemInvoice.currency_account),
                joinedload(ItemInvoice.payment_method),
                joinedload(ItemInvoice.job_order_american_box)
                    .joinedload(JobOrderAmericanBox.american_box),
                joinedload(ItemInvoice.job_order_sheet_carton)
                    .joinedload(JobOrderSheetCarton.sheet_carton),
                joinedload(ItemInvoice.job_order_rolls)
                    .joinedload(JobOrderRolls.roll),
            )
            .all()
        )


    def get_by_id_with_relations(self, invoice_id: int):
        invoice = (
            self.db.query(ItemInvoice)
            .options(
                joinedload(ItemInvoice.currency_account),
                joinedload(ItemInvoice.payment_method),
                joinedload(ItemInvoice.job_order_american_box)
                    .joinedload(JobOrderAmericanBox.american_box),
                joinedload(ItemInvoice.job_order_sheet_carton)
                    .joinedload(JobOrderSheetCarton.sheet_carton),
                joinedload(ItemInvoice.job_order_rolls)
                    .joinedload(JobOrderRolls.roll),
            )
            .filter(ItemInvoice.id == invoice_id)
            .first()
        )

        if not invoice:
            raise HTTPException(status_code=404, detail="Invoice not found")

        return invoice

    def get_all_items_with_job_orders(self):
        american_boxes = (
            self.db.query(AmericanBox)
            .join(JobOrderAmericanBox, JobOrderAmericanBox.american_box_id == AmericanBox.id)
            .distinct()
            .all()
        )

        sheet_cartons = (
            self.db.query(SheetCarton)
            .join(JobOrderSheetCarton, JobOrderSheetCarton.sheet_carton_id == SheetCarton.id)
            .distinct()
            .all()
        )

        rolls = (
            self.db.query(Rolls)
            .join(JobOrderRolls, JobOrderRolls.roll_id == Rolls.id)
            .distinct()
            .all()
        )

        # Return all items combined with type label for clarity
        all_items = (
            [{"type": "american_box", "data": ab} for ab in american_boxes]
            + [{"type": "sheet_carton", "data": sc} for sc in sheet_cartons]
            + [{"type": "roll", "data": r} for r in rolls]
        )

        return all_items

