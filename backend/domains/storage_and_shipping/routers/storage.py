from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.job_order.schemas.job_order_items_schema import (
    JobOrderAmericanBoxDetailsOut,
    JobOrderRollsDetailsOut,
    JobOrderSheetCartonDetailsOut
)
from domains.storage_and_shipping.schemas.storage import StorageBatchOut, StorageCreate, StorageShip, StorageResponse
from domains.storage_and_shipping.services.storage_service import StorageService
from core.jwt_handler import check_any_resource_permission, get_current_user
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["storage"]))])

@router.post("/storage", response_model=StorageResponse)
def register_storage(data: StorageCreate, db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.register_storage(data)

@router.patch("/ship")
def ship_items(payload: StorageShip, db: Session = Depends(get_db), employee:Employee = Depends(get_current_user)):
    service = StorageService(db)
    return service.ship(payload, employee.name)

@router.get(
    "/storage/by-serial/",
    response_model=JobOrderAmericanBoxDetailsOut | JobOrderRollsDetailsOut | JobOrderSheetCartonDetailsOut
)
def get_storage_by_serial(
    data: str = Query(...),
    db: Session = Depends(get_db)
):
    service = StorageService(db)
    return service.get_by_serial(data)

@router.get("/storage/batches", response_model = List[StorageBatchOut])
def get_storage_batches(db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.get_all_batches()

@router.get("/storage_batch/by-serial/", response_model=StorageBatchOut)
def get_storages_by_serials(
    data: str = Query(...),
    db: Session = Depends(get_db)
):
    service = StorageService(db)
    return service.get_batch_by_serial(data)

@router.get("/invoices-pdf")
def get_invoice_data_pdf(
    batch_ids: list[str] = Query(..., description="Packing list batch IDs"),
    db: Session = Depends(get_db),
):
    service = StorageService(db)
    return service.get_invoice_data(batch_ids)

@router.get("/packing-lists")
def get_all_packing_lists(db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.get_all_packing_lists()

@router.get("/packing-list-items")
def get_all_packing_list_items(db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.get_all_packing_list_items()

@router.get("/packing-list/{packing_list_id}")
def get_full_packing_list(packing_list_id: int, db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.get_by_packing_list_id(packing_list_id)

@router.get("/packing-list-item/{item_id}", response_model=StorageResponse)
def get_packing_list_item(item_id: int, db: Session = Depends(get_db)):
    service = StorageService(db)
    return service.get_packing_list_item(item_id)