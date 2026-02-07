from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.schemas.supplier_component import SupplierComponentCreate, SupplierComponentRead
from domains.supplier.services.supplier_component_service import SupplierComponentService
from core.database import get_db
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory", "supplier"]))])


@router.post("/", response_model=SupplierComponentRead, status_code=status.HTTP_201_CREATED)
def create_supplier_component(
    data: SupplierComponentCreate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(check_any_resource_permission(["supplier"]))
):
    service = SupplierComponentService(db)
    return service.create_supplier_component(obj_in=data, user_id= current_admin.id, reason="Initial creation")


@router.put("/{comp_id}", response_model=SupplierComponentRead)
def update_supplier_component(
    comp_id: int,
    obj_in: SupplierComponentCreate,
    reason: Optional[str] = None,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    service = SupplierComponentService(db)
    updated = service.update_supplier_component(comp_id=comp_id, obj_in=obj_in, user_id=current_admin.id, reason=reason)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier component not found")
    return updated


@router.get("/{id}", response_model=SupplierComponentRead)
def get_supplier_component(id: int, db: Session = Depends(get_db)):
    service = SupplierComponentService(db)
    component = service.get(id)
    if not component:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier component not found")
    return component


@router.get("/", response_model=List[SupplierComponentRead])
def get_all_supplier_components(db: Session = Depends(get_db)):
    service = SupplierComponentService(db)
    return service.get_all()


@router.get("/supplier/{supplier_id}", response_model=List[SupplierComponentRead])
def get_supplier_components_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    service = SupplierComponentService(db)
    return service.get_all_by_supplier(supplier_id)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_supplier_component(id: int, db: Session = Depends(get_db),current_admin: dict = Depends(get_current_admin)):
    service = SupplierComponentService(db)
    deleted = service.delete(id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier component not found")
    return {"detail": "Deleted successfully"}
