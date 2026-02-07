from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from domains.admin.schemas.tape_types import TapeTypesCreate, TapeTypesResponse
from core.database import get_db
from core.jwt_handler import get_current_admin
from domains.admin.repositories.tape_types_repository import TapeTypesRepository
from domains.admin.services.tape_types_service import TapeTypesService

router = APIRouter()


@router.post("/", response_model=TapeTypesResponse, dependencies=[Depends(get_current_admin)])
def create_tape_type(tape_type: TapeTypesCreate, db: Session = Depends(get_db)):
    service = TapeTypesService(db)
    return service.create(tape_type)

@router.get("/", response_model=List[TapeTypesResponse])
def read_tape_types(db: Session = Depends(get_db)):
    service = TapeTypesService(db)
    return service.get_all()

@router.get("/{tape_type_id}", response_model=TapeTypesResponse)
def read_tape_type(tape_type_id: int, db: Session = Depends(get_db)):
    service = TapeTypesService(db)
    tape_type = service.get(tape_type_id)
    if not tape_type:
        raise HTTPException(status_code=404, detail="Tape type not found")
    return tape_type

@router.delete("/{tape_type_id}", dependencies=[Depends(get_current_admin)])
def delete_tape_type(tape_type_id: int, db: Session = Depends(get_db)):
    service = TapeTypesService(db)
    deleted = service.delete(tape_type_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Tape type not found")
    return {"detail": "Tape type deleted"}