from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.supplier.schemas.component_price_history import ComponentPriceHistoryCreate, ComponentPriceHistoryRead
from domains.supplier.services.component_price_history_service import ComponentPriceHistoryService
from core.jwt_handler import check_any_resource_permission, get_current_admin
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=ComponentPriceHistoryRead)
def create_component_price_history(price_in: ComponentPriceHistoryCreate, db: Session = Depends(get_db)):
    service = ComponentPriceHistoryService(db)
    return service.create(price_in)

@router.get("/{id}", response_model=ComponentPriceHistoryRead)
def get_component_price_history(id: int, db: Session = Depends(get_db)):
    service = ComponentPriceHistoryService(db)
    price_history = service.get(id)
    if not price_history:
        raise HTTPException(status_code=404, detail="Price history not found")
    return price_history

@router.get("/", response_model=List[ComponentPriceHistoryRead])
def get_all_component_price_histories(db: Session = Depends(get_db)):
    service = ComponentPriceHistoryService(db)
    return service.get_all()

@router.delete("/{id}")
def delete_component_price_history(id: int, db: Session = Depends(get_db),current_admin: Employee = Depends(get_current_admin)):
    service = ComponentPriceHistoryService(db)
    deleted = service.delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Price history not found")
    return {"detail": "Price history deleted successfully"}
