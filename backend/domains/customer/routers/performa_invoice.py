from fastapi import APIRouter, Depends, status
from typing import List
from sqlalchemy.orm import Session
from core.database import get_db
from domains.customer.schemas.performa_invoice import (
    PerformaInvoiceCreate,
    PerformaInvoiceUpdate,
    PerformaInvoiceResponse,
)
from domains.customer.services.performa_invoice_service import PerformaInvoiceService
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["invoice","customer", "supplier"]))])

def get_service(db: Session = Depends(get_db)):
    return PerformaInvoiceService(db)


@router.get("/", response_model=List[PerformaInvoiceResponse])
def get_all_invoices(service: PerformaInvoiceService = Depends(get_service)):
    return service.get_all()


@router.get("/{id}", response_model=PerformaInvoiceResponse)
def get_invoice_by_id(id: int, service: PerformaInvoiceService = Depends(get_service)):
    return service.get_by_id(id)

@router.get(
    "/by-currency-account/{currency_account_id}",
    response_model=List[PerformaInvoiceResponse],
)
def get_invoices_by_currency_account(
    currency_account_id: int,
    service: PerformaInvoiceService = Depends(get_service),
):
    return service.get_by_currency_account_id(currency_account_id)


@router.get(
    "/by-accounting/{accounting_id}",
    response_model=List[PerformaInvoiceResponse],
)
def get_invoices_by_accounting(
    accounting_id: int,
    service: PerformaInvoiceService = Depends(get_service),
):
    return service.get_by_accounting_id(accounting_id)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_invoice(
    data: PerformaInvoiceCreate, service: PerformaInvoiceService = Depends(get_service)
):
    return service.create(data)


@router.put("/{id}", response_model=PerformaInvoiceResponse)
def update_invoice(
    id: int, data: PerformaInvoiceUpdate, service: PerformaInvoiceService = Depends(get_service), current_admin=Depends(get_current_admin)
):
    return service.update(id, data)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_invoice(id: int, service: PerformaInvoiceService = Depends(get_service), current_admin=Depends(get_current_admin)):
    service.delete(id)
    return {"detail": f"Performa invoice {id} deleted successfully"}
