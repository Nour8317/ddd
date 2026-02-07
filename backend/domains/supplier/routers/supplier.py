from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.services.supplier_service import SupplierService
from domains.supplier.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["supplier", "inventory"]))])

@router.get("/", response_model=List[SupplierResponse])
def get_suppliers(db: Session = Depends(get_db)):
    return SupplierService(db).get_all()

@router.get("/paper_roll", response_model=List[SupplierResponse])
def get_paper_roll_suppliers(db: Session = Depends(get_db)):
    return SupplierService(db).get_paper_roll_supplier()

@router.get("/component", response_model=List[SupplierResponse])
def get_product_suppliers(db: Session = Depends(get_db)):
    return SupplierService(db).get_component_supplier()

@router.get("/tape", response_model=List[SupplierResponse])
def get_tape_suppliers(db: Session = Depends(get_db)):
    return SupplierService(db).get_tapes_supplier()

@router.get("/{id}", response_model=SupplierResponse)
def get_supplier(id: int, db: Session = Depends(get_db)):
    supplier = SupplierService(db).get(id)
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier

@router.post("/", response_model=SupplierResponse)
def create_supplier(supplier: SupplierCreate, db: Session = Depends(get_db), dependencies=[Depends(check_any_resource_permission(["supplier"]))]):
    service = SupplierService(db)
    created_supplier = service.create(supplier)
    new_code = f"SUPP-{created_supplier.id:04d}"

    updated_supplier = service.update(created_supplier.id, {"code": new_code})

    return updated_supplier

@router.put("/{id}", response_model=SupplierResponse, dependencies=[Depends(get_current_admin)])
def update_supplier(id: int, supplier: SupplierUpdate, db: Session = Depends(get_db)):
    updated = SupplierService(db).update(id, supplier)
    if not updated:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return updated

@router.delete("/{id}", response_model=dict, dependencies=[Depends(get_current_admin)])
def delete_supplier(id: int, db: Session = Depends(get_db)):
    deleted = SupplierService(db).delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return {"detail": "Supplier deleted"}
