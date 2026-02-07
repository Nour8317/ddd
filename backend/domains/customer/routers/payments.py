from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from domains.customer.schemas.payments import PaymentCreate
from domains.customer.services.payments_service import PaymentService
from core.jwt_handler import get_current_admin, check_any_resource_permission
from typing import Optional

router = APIRouter( dependencies=[Depends(check_any_resource_permission(["invoice","customer", "supplier"]))])

@router.get("/")
def list_payments(db: Session = Depends(get_db)):
    return PaymentService(db).list_payments()

from fastapi import UploadFile, File, Form

@router.post("/add")
def add_payment(
    invoice_number: int = Form(...),
    payment_amount: float = Form(...),
    payment_method_id: Optional[int] = Form(None),
    notes: Optional[str] = Form(None),
    additional_fields: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    return PaymentService(db).make_payment(
        invoice_number=invoice_number,
        payment_amount=payment_amount,
        payment_method_id=payment_method_id,
        notes=notes,
        additional_fields=additional_fields,
        file=file
    )

@router.get("/{payment_id}")
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    return PaymentService(db).get_payment(payment_id)
                                                                                                                
@router.get("/payments-by-invoice/{invoice_id}")
def get_payments_by_invoice(invoice_id: int, db: Session = Depends(get_db)):
    return PaymentService(db).get_payments_by_invoice(invoice_id)

@router.get("/payments-by-currency-account/{currency_account_id}")
def get_payments_by_currency_account(currency_account_id: int, db: Session = Depends(get_db)):
    return PaymentService(db).get_payments_by_currency_account(currency_account_id)

@router.put("/{payment_id}")
def update_payment(payment_id: int, data: PaymentCreate, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return PaymentService(db).update_payment(payment_id, data)

@router.delete("/{payment_id}")
def delete_payment(payment_id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return PaymentService(db).delete_payment(payment_id)

