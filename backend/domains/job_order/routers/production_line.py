from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from core.database import get_db
from domains.job_order.repositories.production_line_repository import ProductionLineRepository
from domains.job_order.schemas.production_line import (
    ProductionLineCreate,
    ProductionLineOut
)
from domains.job_order.services.production_service import ProductionLineService
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["orders"]))])

@router.get("/", response_model=List[ProductionLineOut])
def get_all_production_lines(db: Session = Depends(get_db)):
    repo = ProductionLineRepository(db)
    return repo.get_all()


@router.get("/{id}", response_model=ProductionLineOut)
def get_production_line(id: int, db: Session = Depends(get_db)):
    repo = ProductionLineRepository(db)
    production_line = repo.get(id)
    if not production_line:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Production line not found"
        )
    return production_line


@router.get("/job-order/{job_order_id}", response_model=List[ProductionLineOut])
def get_by_job_order(job_order_id: int, db: Session = Depends(get_db)):
    repo = ProductionLineRepository(db)
    return repo.get_by_job_order(job_order_id)


@router.get("/job-order/{job_order_id}/pending-step", response_model=Optional[ProductionLineOut])
def get_pending_step(job_order_id: int, db: Session = Depends(get_db)):
    repo = ProductionLineRepository(db)
    step = repo.get_pending_step(job_order_id)
    if not step:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No pending step found"
        )
    return step


@router.post("/", response_model=ProductionLineOut, status_code=status.HTTP_201_CREATED)
def create_production_line(data: ProductionLineCreate, db: Session = Depends(get_db)):
    service = ProductionLineService(db)

    try:
        new_step = service.add_production_step(
            job_order_id=data.job_order_id,
            step_id=data.step_id,
            quantity=data.quantity,
            sheet_weight=data.weight,
            serial_number=data.serial_number,
            length=data.length,
            width=data.width,
            actual_meter_length=data.actual_meter_length,
            status=data.status,
        )
        return new_step
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    

@router.patch("/{step_id}/status", response_model=ProductionLineOut)
def update_step_status(step_id: int, new_status: str, db: Session = Depends(get_db)):
    repo = ProductionLineRepository(db)
    updated_step = repo.update_step_status(step_id, new_status)
    if not updated_step:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Step not found"
        )
    return updated_step

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_production_line(id: int, db: Session = Depends(get_db),dependent=Depends(get_current_admin)):
    repo = ProductionLineRepository(db)
    success = repo.delete(id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Production line not found"
        )
    return {"message": "Deleted successfully"}
