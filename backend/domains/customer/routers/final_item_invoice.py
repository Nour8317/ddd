from fastapi import APIRouter, Depends, File, UploadFile,Form
from typing import Optional
from sqlalchemy.orm import Session
from core.database import get_db
from domains.customer.services.final_item_invoice_service import FinalItemInvoiceService
from domains.customer.schemas.final_item_invoice import FinalItemInvoiceCreate, FinalItemInvoiceResponse, FinalItemInvoiceUpdate
from core.jwt_handler import get_current_admin, check_any_resource_permission
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["invoice","customer"]))])


@router.post("/", response_model=FinalItemInvoiceResponse)
def create_invoice(
    item_serial_number: str = Form(...),
    tax_percentage: Optional[float] = Form(None),
    discount_percentage: Optional[float] = Form(None),
    additional_attributes: Optional[str] = Form(None),  
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["invoice","customer"]))
):
    service = FinalItemInvoiceService(db)
    return service.create_invoice(
        item_serial_number=item_serial_number,
        tax_percentage=tax_percentage,
        discount_percentage=discount_percentage,
        additional_attributes=additional_attributes,
        file=file,
        user_id=current_user.id
    )

@router.get("/")
def list_invoices(db: Session = Depends(get_db)):
    return FinalItemInvoiceService(db).list_invoices()

@router.get("/{invoice_id}")
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    return FinalItemInvoiceService(db).get_invoice(invoice_id)

@router.get("/invoices-by-customer/{customer_id}")
def get_invoices_by_customer(customer_id: int, db: Session = Depends(get_db)):
    return FinalItemInvoiceService(db).get_invoices_by_customer(customer_id)

@router.get("/currency-account/{currency_account_id}")
def get_invoices_by_currency_account(currency_account_id: int, db: Session = Depends(get_db)):
    return FinalItemInvoiceService(db).get_invoices_by_currency_account(currency_account_id)


@router.put("/{invoice_id}")
def update_invoice(invoice_id: int, data: FinalItemInvoiceUpdate, db: Session = Depends(get_db)):
    return FinalItemInvoiceService(db).update_invoice(invoice_id, data)



@router.delete("/{invoice_id}")
def delete_invoice(invoice_id: int, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    return FinalItemInvoiceService(db).delete_invoice(invoice_id)