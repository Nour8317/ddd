from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from core.database import get_db
from domains.supplier.schemas.component_payment import ComponentPaymentCreate, ComponentPaymentRead
from domains.supplier.services.component_payment_service import ComponentPaymentService
from domains.employee.models.employee import Employee
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=ComponentPaymentRead)
def create_component_payment(
    component_invoice_id: int = Form(...),
    amount: float = Form(...),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    service = ComponentPaymentService(db)
    return service.create(component_invoice_id, amount, file)

@router.get("/{id}", response_model=ComponentPaymentRead)
def get_component_payment(id: int, db: Session = Depends(get_db)):
    service = ComponentPaymentService(db)
    payment = service.get(id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment

@router.get("/by-currency/{curr_id}")
def get_by_currency(curr_id:int, db: Session = Depends(get_db)):
    service = ComponentPaymentService(db)
    payments = service.get_by_currency(curr_id)
    if not payments:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payments


@router.get("/", response_model=List[ComponentPaymentRead])
def get_all_component_payments(db: Session = Depends(get_db)):
    service = ComponentPaymentService(db)
    return service.get_all()

@router.put("/{id}", response_model=ComponentPaymentRead)
def update_component_payment(id: int, payment_in: ComponentPaymentCreate, db: Session = Depends(get_db)):
    service = ComponentPaymentService(db)
    updated_payment = service.update(id, payment_in)
    if not updated_payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return updated_payment

@router.delete("/{id}")
def delete_component_payment(id: int, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    service = ComponentPaymentService(db)
    deleted = service.delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Payment not found")
    return {"detail": "Payment deleted successfully"}
