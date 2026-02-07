from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from domains.supplier.services.product_service import ProductService
from domains.supplier.schemas.product import ProductCreate, ProductResponse
from domains.employee.models.employee import Employee
from typing import List
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(prefix="/products", tags=["Products"], dependencies=[Depends(check_any_resource_permission(["inventory", "supplier"]))])

@router.post("/", response_model=ProductResponse)
def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    
):
    service = ProductService(db)
    product = service.create_product(product_in)
    return product

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    
):
    service = ProductService(db)
    product = service.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/", response_model=List[ProductResponse])
def get_all_products(
    db: Session = Depends(get_db),
    
):
    service = ProductService(db)
    return service.get_all()

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    obj_in: dict,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin),
):
    service = ProductService(db)
    product = service.update(product_id, obj_in)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: Employee = Depends(get_current_admin),
):
    service = ProductService(db)
    success = service.delete(product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"status": True, "message": "Deleted successfully"}
