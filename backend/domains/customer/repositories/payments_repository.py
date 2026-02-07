from shared.base import BaseRepository
from domains.customer.models.payments import FinalPayment
from sqlalchemy.orm import Session
from domains.customer.models.final_item_invoice import FinalItemInvoice
from domains.admin.models.payment_methods import PaymentMethods

class PaymentRepository(BaseRepository[FinalPayment]):
    def __init__(self, db: Session):
        super().__init__(FinalPayment, db)

    def get_all_payments(self):
        payments = (self.db.query(FinalPayment)
        .join(PaymentMethods, FinalPayment.payment_method_id == PaymentMethods.id, isouter=True)
        .all())
        return payments

    def get_payments_by_invoice(self, invoice_id: int):
        payments = (self.db.query(FinalPayment)
        .join(PaymentMethods, FinalPayment.payment_method_id == PaymentMethods.id, isouter=True)
        .filter(FinalPayment.invoice_id == invoice_id).all())
        return payments

    def get_by_id(self, id: int):
        payment = (
            self.db.query(FinalPayment, PaymentMethods.name.label("payment_method_name"))
            .join(PaymentMethods, FinalPayment.payment_method_id == PaymentMethods.id, isouter=True)
            .filter(FinalPayment.id == id)
            .first()
        )

        if payment:
            payment_data = payment[0].__dict__.copy()
            payment_data["payment_method_name"] = payment[1] 
            payment_data.pop("_sa_instance_state", None)  
            return payment_data

        return None

    def get_payments_by_currency_account(self, currency_account_id: int):
        payments = (
            self.db.query(FinalPayment, FinalItemInvoice.invoice_number)
            .join(FinalItemInvoice, FinalPayment.invoice_id == FinalItemInvoice.id)
            .join(PaymentMethods, FinalPayment.payment_method_id == PaymentMethods.id, isouter=True)
            .filter(FinalPayment.currency_account_id == currency_account_id)
            .all()
        )

        result = []
        for payment, invoice_number in payments:
            payment_data = payment.__dict__.copy()  
            payment_data["invoice_number"] = invoice_number 
            payment_data.pop("_sa_instance_state", None)
            result.append(payment_data)

        return result
