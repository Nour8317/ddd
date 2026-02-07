from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.customer.services.item_invoice_service import ItemInvoiceService
from domains.customer.schemas.item_invoice import (
    ItemInvoiceCreate,
    ItemInvoiceUpdate,
    ItemInvoiceResponse
)
from core.jwt_handler import get_current_admin, check_any_resource_permission


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["invoice"]))])


def get_service(db: Session = Depends(get_db)):
    return ItemInvoiceService(db)


@router.post("/", response_model=ItemInvoiceResponse, status_code=status.HTTP_201_CREATED)
def create_invoice(data: ItemInvoiceCreate, service: ItemInvoiceService = Depends(get_service)):
    return service.create_invoice(data.dict())

@router.get("/items")
def get_all_items_with_job_orders(service: ItemInvoiceService = Depends(get_service)):
    return service.get_all_items_with_job_orders()

@router.get("/", response_model=List[ItemInvoiceResponse])
def get_all_invoices(service: ItemInvoiceService = Depends(get_service)):
    return service.get_all_invoices()


@router.get("/{invoice_id}", response_model=ItemInvoiceResponse)
def get_invoice(invoice_id: int, service: ItemInvoiceService = Depends(get_service)):
    invoice = service.get_invoice_by_id(invoice_id)
    if not invoice:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found.")
    return invoice


@router.put("/{invoice_id}", response_model=ItemInvoiceResponse)
def update_invoice(invoice_id: int, data: ItemInvoiceUpdate, service: ItemInvoiceService = Depends(get_service)):
    updated_invoice = service.update_invoice(invoice_id, data.dict(exclude_unset=True))
    if not updated_invoice:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found.")
    return updated_invoice


@router.delete("/{invoice_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_invoice(invoice_id: int, service: ItemInvoiceService = Depends(get_service), current_admin=Depends(get_current_admin)):
    success = service.delete_invoice(invoice_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invoice not found.")
