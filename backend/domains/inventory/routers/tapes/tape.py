from typing import List
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from domains.inventory.services.tape import TapeService
from domains.inventory.schemas.tape import TapeCreate, TapeResponse, TapeDetail
from core.database import get_db
from core.jwt_handler import get_current_admin, get_current_user, check_any_resource_permission
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=List[TapeResponse])
def create_tape(
    tape_data: TapeCreate,
    db: Session = Depends(get_db)
):
    service = TapeService(db)
    return service.create_tape(tape_data.model_dump())


@router.get("/", response_model=list[TapeResponse])
def get_all_tapes(db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.get_all_tapes()

@router.get("/{tape_id}", response_model=TapeDetail)
def get_tape(tape_id: int, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.get_tape(tape_id)

@router.get("/by-summary/{summary_id}", response_model=list[TapeResponse])
def get_tapes_by_summary(summary_id: int, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.get_all_by_summary_id(summary_id)

@router.get("/by-serial/{serial_number}", response_model=TapeDetail)
def get_tape_by_serial_number(serial_number: str, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.get_by_serial_number(serial_number)

@router.put("/{tape_id}", response_model=TapeResponse)
def update_tape(tape_id: int, quantity: int, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.update_tape(tape_id, quantity)

@router.patch("/{tape_id}", response_model=TapeResponse)
def deduct_tape_quantity(tape_id: int, quantity: int, weight: float, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.deduct_tape_quantity(tape_id, quantity, weight)

@router.patch("/{serial_number}/deduct", response_model=TapeDetail)
def deduct_weight_and_length(
    serial_number: str,
    deducted_weight: float = Query(..., gt=0, description="Amount of weight to deduct"),
    deducted_length: float = Query(..., gt=0, description="Amount of length to deduct"),
    db: Session = Depends(get_db),
    employee: Employee = Depends(get_current_user)
):

    service = TapeService(db)
    return service.deduct_weight_and_length(
        serial_number=serial_number,
        deducted_weight=deducted_weight,
        deducted_length=deducted_length,
        deducted_by=employee.name
    )

@router.delete("/{tape_id}", status_code=status.HTTP_200_OK, dependencies=[Depends(get_current_admin)])
def delete_tape(tape_id: int, db: Session = Depends(get_db)):
    service = TapeService(db)
    return service.delete_tape(tape_id)

