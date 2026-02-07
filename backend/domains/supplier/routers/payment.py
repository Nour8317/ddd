from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from typing import Optional
from sqlalchemy.orm import Session
from core.database import get_db
from domains.supplier.services.payment_service import PaymentService
from domains.supplier.schemas.payment import PaymentRead
from core.jwt_handler import get_current_admin
from domains.employee.models.employee import Employee
import json
from domains.supplier.schemas.payment import PaymentCreate

router = APIRouter()

@router.post("/", response_model=PaymentRead)
async def create_payment(
    invoice_id: int = Form(...),
    amount: float = Form(...),
    notes: Optional[str] = Form(None),
    payment_method_id: Optional[int] = Form(None),
    additional_fields: Optional[str] = Form(None),
    file: UploadFile | None = File(None),
    db: Session = Depends(get_db),
):
    parsed_additional_fields = None
    
    if additional_fields:
        additional_fields = additional_fields.strip()
        
        if additional_fields and additional_fields.lower() != "null":
            try:
                parsed_additional_fields = json.loads(additional_fields)
            except json.JSONDecodeError as e:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Invalid JSON format in additional_fields: {str(e)}"
                )
    
    data = PaymentCreate(
        invoice_id=invoice_id,
        amount=amount,
        notes=notes,
        payment_method_id=payment_method_id,
        additional_fields=parsed_additional_fields,
    )
    
    try:
        return PaymentService(db).create(data, file)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{id}", response_model=dict)
async def get_payment(id: int, db: Session = Depends(get_db)):
    return PaymentService(db).get(id)


@router.get("/currency/{currency_id}")
async def get_payments_by_currency(currency_id: int, db: Session = Depends(get_db)):
    return PaymentService(db).get_by_currency_id(currency_id)


@router.get("/", response_model=list[PaymentRead])
async def list_payments(db: Session = Depends(get_db)):
    return PaymentService(db).list()


@router.put("/{id}", response_model=PaymentRead)
async def update_payment(
    id: int,
    data: dict,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin),
):
    return PaymentService(db).update(id, data)


@router.delete("/{id}")
async def delete_payment(
    id: int,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin),
):
    return PaymentService(db).delete(id)
