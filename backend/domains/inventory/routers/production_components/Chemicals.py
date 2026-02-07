from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from core.jwt_handler import get_current_admin, check_any_resource_permission
from domains.inventory.schemas.chemicals import ChemicalsCreate, ChemicalsUpdate, ChemicalsOut
from domains.inventory.repositories.chemicals_repository import ChemicalsRepository
from domains.inventory.services.chemicals_service import ChemicalsService

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=ChemicalsOut)
def create_chemical(data: ChemicalsCreate, db: Session = Depends(get_db)):
    repo = ChemicalsRepository(db)
    return repo.create(data)


@router.get("/", response_model=list[ChemicalsOut])
def get_all_chemicals(db: Session = Depends(get_db)):
    repo = ChemicalsRepository(db)
    return repo.get_all()


@router.get("/{chemical_id}", response_model=ChemicalsOut)
def get_chemical(chemical_id: int, db: Session = Depends(get_db)):
    repo = ChemicalsRepository(db)
    row = repo.get_by_id(chemical_id)
    if not row:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return row


@router.put("/{chemical_id}", response_model=ChemicalsOut)
def update_chemical(chemical_id: int, data: ChemicalsUpdate, db: Session = Depends(get_db)):
    repo = ChemicalsRepository(db)
    updated = repo.update(chemical_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return updated

@router.patch("/{chemical_id}", response_model=ChemicalsOut)
def deduct_chemical_quantity(chemical_id: int, quantity: int,weight:float, db: ChemicalsService = Depends(get_db)):
    return ChemicalsService(db).deduct_quantity(chemical_id, quantity,weight)


@router.delete("/{chemical_id}", dependencies=[Depends(get_current_admin)])
def delete_chemical(chemical_id: int, db: Session = Depends(get_db)):
    repo = ChemicalsRepository(db)
    deleted = repo.delete(chemical_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return {"detail": "Chemical deleted successfully"}
