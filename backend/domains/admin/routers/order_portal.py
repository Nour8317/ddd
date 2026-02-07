from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from domains.admin.schemas.order_portal import (
    OrderPortalCreate,
    OrderPortalUpdate,
    OrderPortalRead
)
from core.database import get_db
from domains.admin.services.order_portal_service import OrderPortalService
from core.jwt_handler import get_current_admin, check_any_resource_permission


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["required orders"]))])

@router.get("/", response_model=List[OrderPortalRead])
def get_orders(db: Session = Depends(get_db)):
    return OrderPortalService(db).get_all_orders()

@router.get("/pending",response_model=List[OrderPortalRead])
def get_pending_orders(db:Session = Depends(get_db)):
    return OrderPortalService(db).get_pending_orders()

@router.get("/in_progress",response_model=List[OrderPortalRead])
def get_in_progress_orders(db:Session = Depends(get_db)):
    return OrderPortalService(db).get_in_progress_orders()


@router.get("/ordered",response_model=List[OrderPortalRead])
def get_ordered_orders(db:Session = Depends(get_db)):
    return OrderPortalService(db).get_ordered_orders()

@router.get("/{id}", response_model=OrderPortalRead)
def get_order(id: int, db: Session = Depends(get_db)):
    try:
        return OrderPortalService(db).get_order(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/", response_model=OrderPortalRead)
def create_order(data: OrderPortalCreate, db: Session = Depends(get_db),current_admin=Depends(get_current_admin)):
    return OrderPortalService(db).create_order(data)

@router.put("/{id}", response_model=OrderPortalRead)
def update_order(id: int, data: OrderPortalUpdate, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    try:
        return OrderPortalService(db).update_order(id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}")
def delete_order(id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    try:
        return OrderPortalService(db).delete_order(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
