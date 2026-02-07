from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.services.ton_price_history_service import TonPriceHistoryService
from domains.supplier.schemas.ton_price_history import TonPriceHistoryResponse
from core.jwt_handler import check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.get("/", response_model=List[TonPriceHistoryResponse])
def get_price_history(db: Session = Depends(get_db)):
    return TonPriceHistoryService(db).get_all()

@router.get("/{id}", response_model=TonPriceHistoryResponse)
def get_price_history_item(id: int, db: Session = Depends(get_db)):
    obj = TonPriceHistoryService(db).get(id)
    if not obj:
        raise HTTPException(status_code=404, detail="Price history not found")
    return obj
