from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.services.supplier_currency_account_service import SupplierCurrencyAccountService
from domains.supplier.schemas.supplier_currency_account import SupplierCurrencyAccountCreate, SupplierCurrencyAccountResponse
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory", "supplier"]))])

@router.get("/", response_model=List[SupplierCurrencyAccountResponse])
def get_accounts(db: Session = Depends(get_db)):
    return SupplierCurrencyAccountService(db).get_all()

@router.get("/{id}", response_model=SupplierCurrencyAccountResponse)
def get_account(id: int, db: Session = Depends(get_db)):
    obj = SupplierCurrencyAccountService(db).get(id)
    if not obj:
        raise HTTPException(status_code=404, detail="Account not found")
    return obj

@router.get("/by_supplier/{supp_id}", response_model=List[SupplierCurrencyAccountResponse])
def get_by_supp(supp_id:int, db: Session = Depends(get_db)):
    try:
        obj = SupplierCurrencyAccountService(db).get_by_supp(supp_id)
        
        return obj
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving supplier currency accnouts: {str(e)}")


@router.post("/", response_model=SupplierCurrencyAccountResponse)
def create_account(account: SupplierCurrencyAccountCreate, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["supplier"]))):
    return SupplierCurrencyAccountService(db).create(account)

# @router.put("/{id}", response_model=SupplierCurrencyAccountResponse)
# def update_account(id: int, account: SupplierCurrencyAccountUpdate, db: Session = Depends(get_db)):
#     updated = SupplierCurrencyAccountService(db).update(id, account)
#     if not updated:
#         raise HTTPException(status_code=404, detail="Account not found")
#     return updated

@router.delete("/{id}", dependencies=[Depends(get_current_admin)])
def delete_account(id: int, db: Session = Depends(get_db)):
    deleted = SupplierCurrencyAccountService(db).delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Account not found")
    return {"detail": "Account deleted"}
