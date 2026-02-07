from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import get_current_admin
from core.database import get_db
from domains.admin.schemas.payment_method_attributes import (
    PaymentMethodAttributeCreate,
    PaymentMethodAttributeUpdate,
    PaymentMethodAttributeResponse,
)
from domains.admin.services.payment_method_attributes import PaymentMethodAttributesService

router = APIRouter(dependencies=[Depends(get_current_admin)]  )

def get_service(db: Session = Depends(get_db)):
    return PaymentMethodAttributesService(db)

@router.get("/", response_model=List[PaymentMethodAttributeResponse])
def get_all(service: PaymentMethodAttributesService = Depends(get_service)):
    return service.get_all()

@router.get("/by-method/{payment_method_id}", response_model=List[PaymentMethodAttributeResponse])
def get_by_payment_method_id(payment_method_id: int, service: PaymentMethodAttributesService = Depends(get_service)):
    return service.get_by_payment_method_id(payment_method_id)

@router.get("/{id}", response_model=PaymentMethodAttributeResponse)
def get_by_id(id: int, service: PaymentMethodAttributesService = Depends(get_service)):
    return service.get_by_id(id)

@router.post("/", response_model=PaymentMethodAttributeResponse, status_code=status.HTTP_201_CREATED)
def create(data: PaymentMethodAttributeCreate, service: PaymentMethodAttributesService = Depends(get_service)):
    return service.create(data)

@router.put("/{id}", response_model=PaymentMethodAttributeResponse)
def update(id: int, data: PaymentMethodAttributeUpdate, service: PaymentMethodAttributesService = Depends(get_service)):
    return service.update(id, data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: PaymentMethodAttributesService = Depends(get_service), dependent=Depends(get_current_admin)):
    service.delete(id)
    return {"detail": "Payment method attribute deleted successfully"}
