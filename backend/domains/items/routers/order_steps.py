from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.items.schemas.order_steps import OrderStepCreate, OrderStepResponse, OrderStepUpdate
from domains.items.services.order_steps_service import OrderStepService
from core.jwt_handler import get_current_admin, check_any_resource_permission


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["orders", "job order"]))])

@router.post("/", response_model=List[OrderStepResponse])
def create_order_steps(steps: List[OrderStepCreate], db: Session = Depends(get_db)):
    service = OrderStepService(db)
    return service.create_order_steps(steps)

@router.get("/{step_id}", response_model=OrderStepResponse)
def get_order_step(step_id: int, db: Session = Depends(get_db)):
    service = OrderStepService(db)
    step = service.get_order_step(step_id)
    if not step:
        raise HTTPException(status_code=404, detail="OrderStep not found")
    return step

@router.get("/by-item/{id}", response_model=List[OrderStepResponse])
def get_order_step(id: int, item:str, db: Session = Depends(get_db)):
    service = OrderStepService(db)
    step = service.get_by_item(item, id)
    if not step:
        raise HTTPException(status_code=404, detail="OrderStep not found")
    return step

@router.get("/", response_model=List[OrderStepResponse])
def list_order_steps(db: Session = Depends(get_db)):
    service = OrderStepService(db)
    return service.list_order_steps()

@router.put("/{step_id}", response_model=OrderStepResponse)
def update_order_step(step_id: int, step: OrderStepUpdate, db: Session = Depends(get_db)):
    service = OrderStepService(db)
    updated = service.update_order_step(step_id, step)
    if not updated:
        raise HTTPException(status_code=404, detail="OrderStep not found")
    return updated

@router.delete("/{step_id}")
def delete_order_step(step_id: int, db: Session = Depends(get_db), dependent=Depends(get_current_admin)):
    service = OrderStepService(db)
    deleted = service.delete_order_step(step_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="OrderStep not found")
    return {"ok": True}
