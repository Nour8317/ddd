from fastapi import APIRouter, Depends
from core.database import get_db
from sqlalchemy.orm import Session
from domains.job_order.services.job_order_items_service import JobOrderItemsService
from domains.job_order.schemas.job_order_items_schema import (JobOrderItemsResponse, 
JobOrderAmericanBoxDetailsOut,
JobOrderRollsDetailsOut, 
JobOrderSheetCartonDetailsOut
)
from core.jwt_handler import  check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["orders", "job order","storage","QC","customer"]))])

@router.get("/", response_model=JobOrderItemsResponse)
def get_all(db: Session = Depends(get_db)):
    service = JobOrderItemsService(db)
    return service.get_pending_for_qc_items()

@router.get("/american-box/{junction_id}", response_model=JobOrderAmericanBoxDetailsOut)
def get_american_box_detail(junction_id: int, db: Session = Depends(get_db)):
    service = JobOrderItemsService(db)
    return service.get_american_box_detail(junction_id)

@router.get("/roll/{junction_id}", response_model=JobOrderRollsDetailsOut)
def get_roll_detail(junction_id: int, db: Session = Depends(get_db)):
    service = JobOrderItemsService(db)
    return service.get_roll_detail(junction_id)

@router.get("/sheet-carton/{junction_id}", response_model=JobOrderSheetCartonDetailsOut)
def get_sheet_carton_detail(junction_id: int, db: Session = Depends(get_db)):
    service = JobOrderItemsService(db)
    return service.get_sheet_carton_detail(junction_id)

@router.get("/job-order-items/by-serial-number", response_model=JobOrderAmericanBoxDetailsOut | JobOrderSheetCartonDetailsOut | JobOrderRollsDetailsOut)
def get_items(serial_number: str, db: Session = Depends(get_db)):
    service = JobOrderItemsService(db)
    return service.get_by_serial_number(serial_number)
