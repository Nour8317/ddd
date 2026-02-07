from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.schemas.purchase_order import PurchaseOrderCreate, PurchaseOrderRead, PurchaseOrderSupplierRead
from domains.supplier.services.purchase_order_service import PurchaseOrderService
from core.jwt_handler import check_any_resource_permission, get_current_admin

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory", "supplier"]))])

@router.post("/", response_model=PurchaseOrderRead)
def create_purchase_order(obj_in: PurchaseOrderCreate, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).create(obj_in)

@router.get("/{id}", response_model=PurchaseOrderSupplierRead)
def get_purchase_order(id: int, db: Session = Depends(get_db)):
    service = PurchaseOrderService(db)
    return service.get_po_by_id_with_supplier(id)

@router.get("/by_po_number/{po_number}", response_model=PurchaseOrderRead)
def get_purchase_order_by_po_number(po_number: str, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_by_po_number(po_number)

@router.get("/by_supplier_product/{supplier_product_id}", response_model=list[PurchaseOrderRead])
def get_purchase_orders_by_supplier_product(supplier_product_id: int, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_by_supplier_product(supplier_product_id)   

@router.get("/by_supplier/{supplier_id}", response_model=list[PurchaseOrderRead])
def get_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_by_supplier(supplier_id)

@router.get("/pending_by_supplier/{supplier_id}", response_model=list[PurchaseOrderRead])
def get_pending_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_pending_by_supplier(supplier_id)

@router.get("/received_by_supplier/{supplier_id}")
def get_received_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_received_by_supplier(supplier_id)

@router.get("/invoiced_by_supplier/{supplier_id}", response_model=list[PurchaseOrderRead])
def get_invoiced_purchase_orders_by_supplier(supplier_id: int, db: Session = Depends(get_db)):
    return PurchaseOrderService(db).get_invoiced_by_supplier(supplier_id)

@router.get("/", response_model=list[PurchaseOrderSupplierRead])
def list_purchase_orders(db: Session = Depends(get_db)):
    return PurchaseOrderService(db).list_with_supplier()

@router.put("/{id}", response_model=PurchaseOrderRead)
def update_purchase_order(id: int, data: dict, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    return PurchaseOrderService(db).update(id, data)

@router.delete("/{id}")
def delete_purchase_order(id: int, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    return PurchaseOrderService(db).delete(id)
