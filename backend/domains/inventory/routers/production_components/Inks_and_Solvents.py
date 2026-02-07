from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import check_any_resource_permission, get_current_admin
from core.database import get_db
from domains.inventory.schemas.ink_and_solvents import InksandSolventsOut, InksandSolventsCreate
from domains.inventory.repositories.inks_and_solvents_repository import InksandSolventsRepository
from domains.inventory.services.inks_and_solvents_service import InksandSolventsService


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=InksandSolventsOut)
def create_ink(data: InksandSolventsCreate, db: Session = Depends(get_db)):
    service = InksandSolventsService(db)
    return service.create(data)


@router.get("/", response_model=List[InksandSolventsOut])
def get_all_inks(db: Session = Depends(get_db)):
    repo = InksandSolventsRepository(db)
    return repo.get_all()


@router.get("/{ink_id}", response_model=InksandSolventsOut)
def get_ink(ink_id: int, db: Session = Depends(get_db)):
    repo = InksandSolventsRepository(db)
    row = repo.get(ink_id)
    if not row:
        raise HTTPException(status_code=404, detail="Ink not found")
    return row


@router.put("/{ink_id}", response_model=InksandSolventsOut)
def update_ink(ink_id: int, data: InksandSolventsCreate, db: Session = Depends(get_db)):
    repo = InksandSolventsRepository(db)
    updated = repo.update(ink_id, data.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Ink not found")
    return updated

@router.patch("/{ink_id}", response_model=InksandSolventsOut)
def deduct_ink_quantity(ink_id: int, quantity: int, weight:float,db: Session = Depends(get_db)):
    return InksandSolventsService(db).deduct_quantity(ink_id, quantity, weight)

@router.delete("/{ink_id}", dependencies=[Depends(get_current_admin)])
def delete_ink(ink_id: int, db: Session = Depends(get_db)):
    repo = InksandSolventsRepository(db)
    deleted = repo.delete(ink_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Ink not found")
    return {"detail": "Ink deleted"}
