from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from core.jwt_handler import get_current_admin, check_any_resource_permission
from domains.inventory.schemas.stitching_material import StitchingMaterialOut, StitchingMaterialCreate
from domains.inventory.services.stitching_material_service import StitchingMaterialService

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=StitchingMaterialOut)
def create_stitching_material(data: StitchingMaterialCreate, db: Session = Depends(get_db)):
    return StitchingMaterialService(db).create_stitching_material(data)


@router.get("/", response_model=List[StitchingMaterialOut])
def get_all_stitching_materials(db: Session = Depends(get_db)):
    return StitchingMaterialService(db).get_all()


@router.get("/{id}", response_model=StitchingMaterialOut)
def get_stitching_material(id: int, db: Session = Depends(get_db)):
    return StitchingMaterialService(db).get_by_id(id)


@router.put("/{id}", response_model=StitchingMaterialOut)
def update_stitching_material(id: int, data: StitchingMaterialCreate, db: Session = Depends(get_db)):
    return StitchingMaterialService(db).update(id, data)

@router.patch("/{id}", response_model=StitchingMaterialOut)
def deduct_stitching_material_quantity(id: int, quantity: int,weight : float, db: Session = Depends(get_db)):
    return StitchingMaterialService(db).deduct_quantity(id, quantity, weight)   

@router.delete("/{id}", dependencies=[Depends(get_current_admin)])
def delete_stitching_material(id: int, db: Session = Depends(get_db)):
    return StitchingMaterialService(db).delete(id)
