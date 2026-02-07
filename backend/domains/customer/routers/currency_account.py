from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.customer.schemas.currency_account import (
    CurrencyAccountCreate,
    CurrencyAccountOrdersOut,
    CurrencyAccountResponse,
)
from domains.customer.services.currency_account_service import CurrencyAccountService
from core.jwt_handler import get_current_admin, check_resource_permission, check_any_resource_permission


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["customer", "supplier"]))])

@router.get("/", response_model=List[CurrencyAccountResponse])
def get_all_accounts(db: Session = Depends(get_db)):
    return CurrencyAccountService(db).get_all()


@router.get("/{id}", response_model=CurrencyAccountResponse)
def get_account(id: int, db: Session = Depends(get_db)):
    return CurrencyAccountService(db).get_by_id(id)

@router.get("/{id}/in-progress-orders", response_model=CurrencyAccountOrdersOut)
def get_in_progress_orders(id: int, db: Session = Depends(get_db)):
    return CurrencyAccountService(db).get_in_progress_orders_by_currency_account_id(id)

@router.get("/by_accounting/{accounting_id}", response_model=List[CurrencyAccountResponse])
def get_accounts_by_accounting(accounting_id: int, db: Session = Depends(get_db)):
    return CurrencyAccountService(db).get_by_accounting_id(accounting_id)


@router.post("/", response_model=CurrencyAccountResponse, status_code=status.HTTP_201_CREATED)
def create_account(
    data: CurrencyAccountCreate,
    db: Session = Depends(get_db),
):
    return CurrencyAccountService(db).create(data.dict())


# @router.put("/{id}", response_model=CurrencyAccountResponse)
# def update_account(
#     id: int,
#     data: CurrencyAccountUpdate,
#     db: Session = Depends(get_db),
#     current_admin=Depends(get_current_admin),
# ):
#     return CurrencyAccountService(db).update(id, data.dict(exclude_unset=True))


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return CurrencyAccountService(db).delete(id)
