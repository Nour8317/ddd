from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from domains.items.services.rolls_service import RollsService
from domains.items.schemas.rolls import RollWithFlutesCreate, RollsOut
from domains.client.schemas.client import ClientOut
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(prefix="/rolls", tags=["rolls"], dependencies=[Depends(check_any_resource_permission(["job orders", "orders", "client account"]))])


@router.post("/", response_model=RollsOut)
async def create_roll_with_flutes(
    roll_data: RollWithFlutesCreate,
    db: Session = Depends(get_db)
):
    service = RollsService(db)
    return service.create_with_flutes(roll_data)

    return RollsOut.model_validate(roll)  # ✅ FORCE Pydantic v2


@router.get("/", response_model=list[RollsOut])
def get_all_rolls(db: Session = Depends(get_db)):
    service = RollsService(db)
    return service.get_all()

@router.get("/clients", response_model=list[ClientOut])
def get_clients(db: Session = Depends(get_db)):
    service = RollsService(db)
    return service.get_clients() 

@router.get("/{id}", response_model=RollsOut)
def get_roll(id: int, db: Session = Depends(get_db)):
    service = RollsService(db)
    return service.get_by_id(id)

@router.get("/{roll_id}/job_orders")
def get_job_orders_for_roll(
    roll_id: int,
    db: Session = Depends(get_db)
):
    return RollsService(db).get_job_orders(roll_id)


@router.get("/by_client/{client_id}", response_model=list[RollsOut])
def get_rolls_by_client(client_id: int, db: Session = Depends(get_db)):
    service = RollsService(db)
    return service.get_by_client_id(client_id)

@router.delete("/{id}")
def delete_roll(id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    service = RollsService(db)
    return service.delete(id)

# @router.put("/{roll_id}", response_model=RollsOut)
# def update_roll(
#     roll_id: int,
#     roll_data: RollWithFlutesCreate,
#     db: Session = Depends(get_db),
#     current_admin=Depends(get_current_admin)
# ):
#     service = RollsService(db)
#     return service.update(roll_id, roll_data)


# @router.put("/{roll_id}/waste", response_model=RollsOut)
# def update_waste(roll_id: int, waste: float, db: Session = Depends(get_db)):
#     service = RollsService(db)
#     return service.update_waste(roll_id, waste)
