from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.inventory.schemas.paper_roll import PaperRollOut, PaperRollCreate, RollPriceRequest
from domains.inventory.services.paper_roll_service import PaperRollService
from core.jwt_handler import check_any_resource_permission, get_current_admin, get_current_user

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory", "supplier","activate job order"]))])


@router.get("/", response_model=List[PaperRollOut])
def list_paper_rolls(db: Session = Depends(get_db)):
    return PaperRollService(db).list()

@router.get("/groups")
def get_duplicate_paper_roll_groups(db: Session = Depends(get_db)):
    return PaperRollService(db).get_groups()

@router.get("/get-return")
def get_return(db: Session = Depends(get_db)):
    return PaperRollService(db).get_return()

@router.get("/{paper_roll_id}", response_model=PaperRollOut)
def get_paper_roll(paper_roll_id: int, db: Session = Depends(get_db)):
    return PaperRollService(db).get(paper_roll_id)

@router.get("/by-serial/{serial_number}", response_model=PaperRollOut)
def get_paper_roll_by_serial(serial_number: str, db: Session = Depends(get_db)):
    return PaperRollService(db).get_by_serial_number(serial_number)

@router.get("/by-raw-material/{raw_material_id}", response_model=List[PaperRollOut])
def get_paper_rolls_by_raw_material(raw_material_id: int, db: Session = Depends(get_db)):
    return PaperRollService(db).get_by_raw_material(raw_material_id)



@router.patch("/rolls/{roll_id}/price", dependencies=[Depends(get_current_admin)])
def price_paper_roll(roll_id: int, data: RollPriceRequest, db: Session = Depends(get_db)):
    return PaperRollService(db).price_roll(roll_id, data)


@router.patch("/{serial_number}")
def use_paper_roll(serial_number: str, db: Session = Depends(get_db)):
    return PaperRollService(db).use_roll(serial_number)


@router.post("/", response_model=PaperRollOut)
def create_paper_roll(data: PaperRollCreate, db: Session = Depends(get_db), weight: Optional[float] = Form(None)):
    return PaperRollService(db).create(data, weight)


@router.put("/{paper_roll_id}", response_model=PaperRollOut)
def update_paper_roll(paper_roll_id: int, data: PaperRollCreate, db: Session = Depends(get_db)):
    return PaperRollService(db).update(paper_roll_id, data)


@router.patch("/set-cost-currency/{barcode}", response_model=PaperRollOut, dependencies=[Depends(get_current_admin)])
def set_paper_roll_cost_currency_by_barcode(barcode: str, cost: float = Form(...), currency: str = Form(...), db: Session = Depends(get_db)):
    return PaperRollService(db).set_cost_currency(barcode, cost, currency)


@router.patch("/update-weight/{roll_id}", response_model=PaperRollOut)
def update_paper_roll_weight(roll_id: int, weight: Optional[float] = Form(None), db: Session = Depends(get_db)):
    return PaperRollService(db).update_weight(roll_id, weight)

@router.patch("/return_roll_weight/{serial}", response_model=PaperRollOut)
def return_paper_roll_weight(
    serial: str,
    weight: float,
    job_order_id: int,
    layer_number: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user)  
):
    service = PaperRollService(db) 
    updated_roll = service.return_weight(serial, weight, job_order_id, layer_number, current_user.id)  
    return updated_roll


@router.delete("/{paper_roll_id}", dependencies=[Depends(get_current_admin)])
def delete_paper_roll(paper_roll_id: int, db: Session = Depends(get_db)):
    return PaperRollService(db).delete(paper_roll_id)
