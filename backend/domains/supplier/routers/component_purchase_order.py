from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from domains.supplier.schemas.component_purchase_order import ComponentPurchaseOrderCreate, ComponentPurchaseOrderRead
from domains.supplier.services.component_purchase_order import ComponentPurchaseOrderService
from core.database import get_db
from core.jwt_handler import check_any_resource_permission, get_current_admin
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.post("/", response_model=ComponentPurchaseOrderRead, status_code=status.HTTP_201_CREATED)
def create_component_purchase_order(
    obj_in: ComponentPurchaseOrderCreate,
    db: Session = Depends(get_db),
):
    service = ComponentPurchaseOrderService(db)
    return service.create(obj_in)


@router.put("/{id}", response_model=ComponentPurchaseOrderRead)
def update_component_purchase_order(
    id: int,
    obj_in: ComponentPurchaseOrderCreate,
    db: Session = Depends(get_db),
):
    service = ComponentPurchaseOrderService(db)
    updated = service.update(id, obj_in)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Component Purchase Order not found")
    return updated

@router.get("/tapes-po", response_model=List[ComponentPurchaseOrderRead])
def get_all_tapes_purchase_orders(db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_tapes_po()

@router.get("/pending-tapes-po/{supplier_id}", response_model=List[ComponentPurchaseOrderRead])
def get_all_tapes_purchase_orders(supplier_id:int ,db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_tapes_pending_po(supplier_id)

@router.get("/received-tapes-po/{supplier_id}")
def get_all_tapes_purchase_orders(supplier_id:int,db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_tapes_received_po(supplier_id)


@router.get("/{id}", response_model=ComponentPurchaseOrderRead)
def get_component_purchase_order(id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    po = service.get(id)
    if not po:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Component Purchase Order not found")
    return po

@router.get("/by-status/{status}", response_model=List[ComponentPurchaseOrderRead])
def get_component_purchase_orders_by_status(status: str, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_by_status(status)

@router.get("/by-supplier/{supplier_id}", response_model=List[ComponentPurchaseOrderRead])
def get_component_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_by_supplier(supplier_id)


@router.get("/all-by-supplier/{supplier_id}", response_model=List[ComponentPurchaseOrderRead])
def get_all_component_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_all_by_supplier(supplier_id)

@router.get("/pending/by-supplier/{supplier_id}", response_model=List[ComponentPurchaseOrderRead])
def get_pending_component_purchase_orders(supplier_id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_pending_by_supplier(supplier_id)

@router.get("/received/by-supplier/{supplier_id}", response_model=List[ComponentPurchaseOrderRead])
def get_received_component_purchase_orders(supplier_id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_received_by_supplier(supplier_id)    

@router.get("/by-po-number/{po_number}", response_model=ComponentPurchaseOrderRead)
def get_component_purchase_order_by_po_number(po_number: str, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    po = service.get_by_po_number(po_number)
    if not po:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Component Purchase Order not found")
    return po

@router.get("/by-supplier-component/{supplier_component_id}", response_model=List[ComponentPurchaseOrderRead])
def get_component_purchase_orders_by_supplier_component(supplier_component_id: int, db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_by_supplier_component(supplier_component_id)

@router.get("/", response_model=List[ComponentPurchaseOrderRead])
def get_all_component_purchase_orders(db: Session = Depends(get_db)):
    service = ComponentPurchaseOrderService(db)
    return service.get_all()


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_component_purchase_order(id: int, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    service = ComponentPurchaseOrderService(db)
    deleted = service.delete(id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Component Purchase Order not found")
    return {"detail": "Deleted successfully"}
