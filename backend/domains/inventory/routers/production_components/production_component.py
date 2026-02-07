from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.inventory.schemas.production_components import ProductionComponentOut, DeductByComponentRequest
from domains.inventory.services.production_component_service import ProductionComponentService
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

def get_service(db: Session = Depends(get_db)):
    return ProductionComponentService(db)

@router.get(
    "/", 
    response_model=List[ProductionComponentOut],
    
)
def get_production_components(service: ProductionComponentService = Depends(get_service)):
    return service.get_all()

@router.get(
    "/get-by-component", 
    response_model=List[ProductionComponentOut],
    
)
def get_by_component(component: str, service: ProductionComponentService = Depends(get_service)):
    return service.get_by_component(component)

@router.patch(
    "/deduct-by-component",
    response_model=ProductionComponentOut,
    
)
def deduct_by_component(id:int,quantity:int,weight:float, service: ProductionComponentService = Depends(get_service)):
    return service.deduct_by_component(id, quantity, weight)
