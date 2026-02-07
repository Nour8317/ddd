from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import check_any_resource_permission, get_current_admin
from core.database import get_db
from domains.admin.schemas.payment_methods import (
    PaymentMethodCreate,
    PaymentMethodUpdate,
    PaymentMethodResponse,
)
from domains.admin.services.payment_methods_service import PaymentMethodsService

router = APIRouter()

def get_service(db: Session = Depends(get_db)):
    return PaymentMethodsService(db)

@router.get("/", response_model=List[PaymentMethodResponse])
def get_all(service: PaymentMethodsService = Depends(get_service)):
    return service.get_all()

@router.get("/{id}", response_model=PaymentMethodResponse)
def get_by_id(id: int, service: PaymentMethodsService = Depends(get_service)):
    return service.get_by_id(id)

@router.post("/", response_model=PaymentMethodResponse, status_code=status.HTTP_201_CREATED)
def create(data: PaymentMethodCreate, service: PaymentMethodsService = Depends(get_service), depends = Depends(check_any_resource_permission("payment methods"))):
    return service.create(data)

@router.put("/{id}", response_model=PaymentMethodResponse)
def update(id: int, data: PaymentMethodUpdate, service: PaymentMethodsService = Depends(get_service), depends = Depends(check_any_resource_permission("payment methods"))):
    return service.update(id, data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: PaymentMethodsService = Depends(get_service), current_admin=Depends(get_current_admin)):
    service.delete(id)
    return {"detail": "Payment method deleted successfully"}
