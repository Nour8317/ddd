from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.customer.schemas.accounting import (
    AccountingCreate,
    AccountingUpdate,
    AccountingResponse,
)
from domains.customer.services.accounting_service import AccountingService
from core.jwt_handler import check_any_resource_permission, get_current_admin
from domains.employee.models.employee import Employee


router = APIRouter()


@router.get("/", response_model=List[AccountingResponse])
def get_all_accountings(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["customer"]))
):
    return AccountingService(db).get_all()


@router.get("/{id}", response_model=AccountingResponse)
def get_accounting(
    id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["customer"]))
):
    return AccountingService(db).get_by_id(id)


@router.get("/by-client-account/{client_account_id}", response_model=AccountingResponse)
def get_accounting_by_client_account_id(
    client_account_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["customer"]))
):
    return AccountingService(db).get_by_client_account_id(client_account_id)


@router.post("/", response_model=AccountingResponse, status_code=status.HTTP_201_CREATED)
def create_accounting(
    data: AccountingCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["customer"]))
):
    return AccountingService(db).create(data.dict(), created_by=current_user.id)


@router.put("/{id}", response_model=AccountingResponse)
def update_accounting(
    id: int,
    data: AccountingUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["customer"]))
):
    return AccountingService(db).update(id, data.dict(exclude_unset=True), updated_by=current_user.id)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_accounting(
    id: int,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin)
):
    return AccountingService(db).delete(id)
