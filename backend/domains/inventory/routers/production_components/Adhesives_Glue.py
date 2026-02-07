from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from core.jwt_handler import check_any_resource_permission, get_current_admin
from domains.inventory.schemas.adhesives_glue import AdhesivesGlueCreate, AdhesivesGlueOut
from domains.inventory.services.adhesives_glue_service import AdhesivesGlueService

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

def get_service(db: Session = Depends(get_db)) -> AdhesivesGlueService:
    return AdhesivesGlueService(db)

@router.post("/", response_model=AdhesivesGlueOut)
def create_glue_material(
    data: AdhesivesGlueCreate,
    service: AdhesivesGlueService = Depends(get_service)
):
    return service.create(data)

@router.get("/", response_model=List[AdhesivesGlueOut])
def get_all_glue_materials(
    service: AdhesivesGlueService = Depends(get_service)
):
    return service.get_all()

@router.get("/{material_id}", response_model=AdhesivesGlueOut)
def get_glue_material(
    material_id: int,
    service: AdhesivesGlueService = Depends(get_service)
):
    return service.get_one(material_id)

@router.put("/{material_id}", response_model=AdhesivesGlueOut)
def update_glue_material(
    material_id: int,
    data: AdhesivesGlueCreate,
    service: AdhesivesGlueService = Depends(get_service)
):
    return service.update(material_id, data)

@router.patch("/{material_id}", response_model=AdhesivesGlueOut)
def deduct_quantity(
    material_id: int,
    quantity: int,
    service: AdhesivesGlueService = Depends(get_service)
):
    return service.deduct_quantity(material_id, quantity)

@router.delete("/{material_id}", dependencies=[Depends(get_current_admin)])
def delete_glue_material(
    material_id: int,
    service: AdhesivesGlueService = Depends(get_service)
):
    service.delete(material_id)
    return {"detail": "Glue material deleted"}
