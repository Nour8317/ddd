from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import check_any_resource_permission, get_current_admin
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.schemas.component_invoice import ComponentInvoiceCreate, ComponentInvoiceRead
from domains.supplier.services.component_invoice_service import ComponentInvoiceService
from typing import Optional

router = APIRouter()

@router.post("/", response_model=ComponentInvoiceRead)
def create_component_invoice(
    component_purchase_order_id: int = Form(...),
    amount: float = Form(...),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["inventory"]))
):
    service = ComponentInvoiceService(db)
    return service.create(component_purchase_order_id, amount, file)


@router.get("/{id}", response_model=ComponentInvoiceRead)
def get_component_invoice(id: int, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["inventory"]))):
    service = ComponentInvoiceService(db)
    invoice = service.get(id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice

@router.get("/", response_model=List[ComponentInvoiceRead])
def get_all_component_invoices(db: Session = Depends(get_db)
    , current_user: Employee = Depends(check_any_resource_permission(["inventory"]))):
    service = ComponentInvoiceService(db)
    return service.get_all()

@router.put("/{id}", response_model=ComponentInvoiceRead)
def update_component_invoice(id: int, invoice_in: ComponentInvoiceCreate, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["inventory"]))):
    service = ComponentInvoiceService(db)
    return service.update(id, invoice_in)

@router.get("/supplier/{supplier_id}")
def get_invoices_by_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["inventory"])),
):
    return ComponentInvoiceService(db).get_component_invoices_by_supplier(supplier_id)

@router.get("/supplier/{supplier_id}/unpaid")
def get_pending_invoices_by_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["inventory"])),
):
    return ComponentInvoiceService(db).get_unpaid_by_supplier(supplier_id)

@router.get("/currency/{currency_id}")
def get_invoices_by_currency(currency_id:int, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["inventory"]))):
    return ComponentInvoiceService(db).get_invoice_by_currency_account(currency_id)

@router.delete("/{id}")
def delete_component_invoice(id: int, db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin)):
    service = ComponentInvoiceService(db)
    deleted = service.delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return {"detail": "Invoice deleted successfully"}
