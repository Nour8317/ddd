from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from domains.supplier.schemas.component import ComponentCreate, ComponentRead
from domains.supplier.services.component_service import ComponentService
from core.database import get_db
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=ComponentRead)
def create_component(obj_in: ComponentCreate, db: Session = Depends(get_db)):
    service = ComponentService(db)
    return service.create_component(obj_in)

@router.post("/tape", response_model=ComponentRead)
def create_tape(obj_in: ComponentCreate, db: Session = Depends(get_db)):
    service = ComponentService(db)
    return service.create_tapes(obj_in)


@router.get("/", response_model=List[ComponentRead])
def get_all_components(db: Session = Depends(get_db)):
    service = ComponentService(db)
    return service.get_all()

@router.get("/tapes", response_model=List[ComponentRead])
def get_all_tapes(db: Session = Depends(get_db)):
    service = ComponentService(db)
    return service.get_tapes()

@router.get("/{id}", response_model=ComponentRead)
def get_component(id: int, db: Session = Depends(get_db)):
    service = ComponentService(db)
    component = service.get(id)
    if not component:
        raise HTTPException(status_code=404, detail="Component not found")
    return component


@router.get("/sku/{sku_code}", response_model=ComponentRead)
def get_by_sku_code(sku_code: str, db: Session = Depends(get_db)):
    service = ComponentService(db)
    component = service.get_by_sku_code(sku_code)
    if not component:
        raise HTTPException(status_code=404, detail="Component not found")
    return component


@router.put("/{id}", response_model=ComponentRead)
def update_component(id: int, obj_in: ComponentCreate, db: Session = Depends(get_db)):
    service = ComponentService(db)
    return service.update(id, obj_in)


@router.delete("/{id}")
def delete_component(id: int, db: Session = Depends(get_db), dependencies=Depends(get_current_admin)):
    service = ComponentService(db)
    if not service.delete(id):
        raise HTTPException(status_code=404, detail="Component not found")
    return {"message": "Component deleted successfully"}
