from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session
from domains.supplier.schemas.invoice import InvoiceCreate, InvoiceRead
from domains.supplier.services.invoice_service import InvoiceService
from domains.employee.models.employee import Employee  
from typing import List, Optional
from core.database import get_db
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["invoice","supplier", "customer"]))])

@router.post("/", response_model=InvoiceRead)
async def create_invoice(
    purchase_order_id: int = Form(...),
    invoice_date: str = Form(...),
    amount: float = Form(...),
    files: Optional[List[UploadFile]] = File(None),
    db: Session = Depends(get_db),
):

    invoice_service = InvoiceService(db)
    data = InvoiceCreate(
        purchase_order_id=purchase_order_id,
        invoice_date=invoice_date,
        amount=amount
    )

    return invoice_service.create(data, files)

@router.post("/create_without_files", response_model=InvoiceRead)
def create_invoice_without_files(
    data: InvoiceCreate,
    db: Session = Depends(get_db),
):
    return InvoiceService(db).create(data)

@router.get("/{id}", response_model=InvoiceRead)
def get_invoice(
    id: int,
    db: Session = Depends(get_db),
    
):
    return InvoiceService(db).get(id)

@router.get("/supplier/{supplier_id}")
def get_invoices_by_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
):
    return InvoiceService(db).get_invoices_by_supplier(supplier_id)

@router.get("/supplier/{supplier_id}/unpaid")
def get_pending_invoices_by_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
):
    return InvoiceService(db).get_unpaid_invoices_by_supplier(supplier_id)

@router.get("/currency/{currency_id}")
def get_invoices_by_currency(currency_id:int, db: Session = Depends(get_db),
    ):
    return InvoiceService(db).get_by_currency_id(currency_id)

@router.get("/", response_model=list[InvoiceRead])
def list_invoices(
    db: Session = Depends(get_db),
):
    return InvoiceService(db).list()

@router.put("/{id}", response_model=InvoiceRead)
def update_invoice(
    id: int,
    data: dict,
    db: Session = Depends(get_db),
):
    return InvoiceService(db).update(id, data)

@router.delete("/{id}")
def delete_invoice(
    id: int,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin),
):
    return InvoiceService(db).delete(id)
