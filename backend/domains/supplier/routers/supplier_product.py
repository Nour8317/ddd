from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
from core.database import get_db
from domains.supplier.services.supplier_product_service import SupplierProductService
from domains.supplier.schemas.supplier_product import (
    SupplierProductCreate,
    SupplierProductUpdate,
    SupplierProductResponse,
)
from core.jwt_handler import check_any_resource_permission, get_current_admin


router = APIRouter(tags=["Products"], dependencies=[Depends(check_any_resource_permission(["inventory", "supplier"]))])

def get_service(db: Session = Depends(get_db)) -> SupplierProductService:
    return SupplierProductService(db)


@router.get("/", response_model=List[SupplierProductResponse])
def get_all_supplier_products(
    service: SupplierProductService = Depends(get_service),
):
    try:
        return service.get_all()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch supplier products: {str(e)}")


@router.get("/by_supplier/{supplier_id}", response_model=List[SupplierProductResponse])
def get_products_by_supplier(
    supplier_id: int,
    service: SupplierProductService = Depends(get_service),
):
    try:
        return service.get_all_by_supplier(supplier_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch supplier's products: {str(e)}")


@router.get("/by_product/{product_id}", response_model=List[SupplierProductResponse])
def get_products_by_product(
    product_id: int,
    service: SupplierProductService = Depends(get_service),
):
    try:
        return service.get_all_by_product(product_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch supplier products by product ID: {str(e)}")


@router.get("/by_supplier_and_product", response_model=SupplierProductResponse)
def get_product_by_supplier_and_product(
    supplier_id: int,
    product_id: int,
    service: SupplierProductService = Depends(get_service),
):
    try:
        obj = service.get_by_supplier_and_product(supplier_id, product_id)
        if not obj:
            raise HTTPException(status_code=404, detail="SupplierProduct not found")
        return obj
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching supplier product: {str(e)}")


@router.get("/{id}", response_model=SupplierProductResponse)
def get_supplier_product(
    id: int,
    service: SupplierProductService = Depends(get_service),
):
    try:
        obj = service.get(id)
        if not obj:
            raise HTTPException(status_code=404, detail="Supplier Product not found")
        return obj
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving supplier product: {str(e)}")
    


@router.post("/", response_model=SupplierProductResponse, status_code=status.HTTP_201_CREATED)
def create_supplier_product(
    data: SupplierProductCreate,
    service: SupplierProductService = Depends(get_service),
    current_user=Depends(check_any_resource_permission(["supplier"])),
):
    try:
        return service.create_supplier_product(
            obj_in=data,
            user_id=current_user.id if hasattr(current_user, "id") else current_user["id"],
            reason="Initial creation",
        )
    except IntegrityError:
        service.db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Supplier product with the same supplier_currency_account_id and product_id already exists.",
        )
    except HTTPException:
        raise
    except Exception as e:
        service.db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create supplier product: {str(e)}")


@router.put("/{id}", response_model=SupplierProductResponse)
def update_supplier_product(
    id: int,
    data: SupplierProductUpdate,
    service: SupplierProductService = Depends(get_service),
    current_admin=Depends(get_current_admin),
):
    try:
        updated = service.update_supplier_product(
            product_id=id,
            obj_in=data,
            user_id=current_admin.id if hasattr(current_admin, "id") else current_admin["id"],
            reason="Price updated",
        )
        if not updated:
            raise HTTPException(status_code=404, detail="SupplierProduct not found")
        return updated
    except HTTPException:
        raise
    except Exception as e:
        service.db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to update supplier product: {str(e)}")


@router.delete("/{id}")
def delete_supplier_product(
    id: int,
    service: SupplierProductService = Depends(get_service),
    current_admin=Depends(get_current_admin),
):
    try:
        deleted = service.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Supplier Product not found")
        return {"detail": "Supplier Product deleted"}
    except HTTPException:
        raise
    except Exception as e:
        service.db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to delete supplier product: {str(e)}")
