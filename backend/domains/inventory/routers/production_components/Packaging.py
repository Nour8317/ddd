from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import get_current_admin, check_any_resource_permission
from core.database import get_db
from domains.inventory.schemas.packaging import PackagingOut, PackagingCreate
from domains.inventory.services.packaging_service import PackagingService

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=PackagingOut)
def create_packaging(packaging: PackagingCreate, db: Session = Depends(get_db)):
    service = PackagingService(db)
    return service.create_packaging(packaging)

@router.get("/", response_model=List[PackagingOut])
def read_packaging(db: Session = Depends(get_db)):
    service = PackagingService(db)
    return service.get_all_packaging()

@router.get("/{packaging_id}", response_model=PackagingOut)
def read_packaging_item(packaging_id: int, db: Session = Depends(get_db)):
    service = PackagingService(db)
    item = service.get_packaging(packaging_id)
    if not item:
        raise HTTPException(status_code=404, detail="Packaging item not found")
    return item

@router.put("/{packaging_id}", response_model=PackagingOut)
def update_packaging(packaging_id: int, updated_data: PackagingCreate, db: Session = Depends(get_db)):
    service = PackagingService(db)
    updated = service.update_packaging(packaging_id, updated_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Packaging item not found")
    return updated
@router.patch("/{packaging_id}", response_model=PackagingOut)
def deduct_packaging_quantity(packaging_id: int, quantity: int, weight:float, db: Session = Depends(get_db)):
    service = PackagingService(db)
    return service.deduct_packaging_quantity(packaging_id, quantity, weight)

@router.delete("/{packaging_id}", dependencies=[Depends(get_current_admin)])
def delete_packaging(packaging_id: int, db: Session = Depends(get_db)):
    service = PackagingService(db)
    deleted = service.delete_packaging(packaging_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Packaging item not found")
    return {"detail": "Packaging item deleted successfully"}
