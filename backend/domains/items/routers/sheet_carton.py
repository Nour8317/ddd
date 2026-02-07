from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session
from typing import List, Optional
import json
from core.database import get_db
from domains.client.schemas.client import ClientOut
from domains.items.services.sheet_carton_service import SheetCartonService
from domains.items.repositories.sheet_carton_repository import SheetCartonRepository
from domains.items.schemas.sheet_carton import SheetCartonOut
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["job orders", "orders", "client account"]))])

def get_service(db: Session = Depends(get_db)):
    return SheetCartonService(SheetCartonRepository(db))

@router.post("/", response_model=SheetCartonOut)
async def create_sheet_carton(
    client_id: int = Form(...),
    item_name: str = Form(...),
    polygon_type: Optional[str] = Form(None),
    polygon_category: Optional[str] = Form(None),
    form_id: Optional[int] = Form(None),
    notes: Optional[str] = Form(None),
    cost: Optional[float] = Form(None),
    # currency: Optional[str] = Form(None),
    accounting_currency_account_id: Optional[int] = Form(None),
    expected_weight: Optional[float] = Form(None),
    ton_price: Optional[float] = Form(None),
    sheet_length: Optional[float] = Form(None),
    sheet_width: Optional[float] = Form(None),
    flutes: str = Form("[]"),
    steps: str = Form("[]"),
    design: Optional[UploadFile] = File(None),
    service: SheetCartonService = Depends(get_service)
):
    flutes_data = json.loads(flutes)
    steps_data = json.loads(steps)

    gsm = service.calculate_gsm(flutes_data, polygon_type) if flutes_data else None
    piece_weight = service.calculate_piece_weight(gsm, sheet_length, sheet_width)

    return service.create_sheet_carton_with_file(
        client_id=client_id,
        item_name=item_name,
        polygon_type=polygon_type,
        polygon_category=polygon_category,
        notes=notes,
        cost=cost,
        form_id=form_id,         
        expected_weight=expected_weight,
        ton_price=ton_price,
        # currency=currency,
        accounting_currency_account_id=accounting_currency_account_id,
        sheet_length=sheet_length,
        sheet_width=sheet_width,
        flutes=flutes_data,
        steps=steps_data,
        design=design,
        gsm=gsm,
        total_weight=piece_weight,
    )



# @router.put("/{sheet_id}", response_model=SheetCartonOut)
# async def update_sheet_carton(
#     sheet_id: int,
#     client_id: int = Form(...),
#     polygon_type: Optional[str] = Form(None),
#     polygon_category: Optional[str] = Form(None),
#     item_name: str = Form(...),
#     # form: Optional[str] = Form(None),
#     form_id: Optional[int] = Form(None),
#     notes: Optional[str] = Form(None),
#     cost: Optional[float] = Form(None),
#     # currency: Optional[str] = Form(None),
#     accounting_currency_account_id: Optional[int] = Form(int),
#     sheet_length: Optional[float] = Form(None),
#     sheet_width: Optional[float] = Form(None),
#     expected_weight: Optional[float] = Form(None),
#     ton_price: Optional[float] = Form(None),
#     flutes: str = Form("[]"),
#     steps: str = Form("[]"),
#     design: Optional[UploadFile] = File(None),
#     service: SheetCartonService = Depends(get_service),
#     current_admin=Depends(get_current_admin),
# ):
#     flutes_data = json.loads(flutes)
#     steps_data = json.loads(steps)
#     gsm = calculate_gsm(flutes_data, polygon_type) if flutes_data else None
#     return service.update_sheet_carton_with_file(
#         sheet_id=sheet_id,
#         client_id=client_id,
#         item_name=item_name,
#         polygon_type=polygon_type,
#         polygon_category=polygon_category,
#         form_id=form_id,
#         notes=notes,
#         cost=cost,
#         accounting_currency_account_id = accounting_currency_account_id,
#         sheet_length=sheet_length,
#         sheet_width=sheet_width,
#         flutes=flutes_data,
#         steps=steps_data,
#         design=design,
#         gsm = gsm,
#     )

@router.get("/", response_model=List[SheetCartonOut])
async def get_sheet_cartons(service: SheetCartonService = Depends(get_service)):
    return service.get_all()


@router.get("/clients/", response_model=List[ClientOut])
async def get_sheetcarton_clients(service: SheetCartonService = Depends(get_service)):
    return service.get_clients()


@router.get("/{sheetcarton_id}", response_model=SheetCartonOut)
async def get_sheet_carton(sheetcarton_id: int, service: SheetCartonService = Depends(get_service)):
    return service.get_by_id(sheetcarton_id)

@router.get("/{carton_id}/job_orders")
def get_job_orders_for_carton(
    carton_id: int,
    service: SheetCartonService = Depends(get_service)
):
    return service.get_job_orders(carton_id)

@router.get("/by_client/{client_id}", response_model = List[SheetCartonOut])
async def get_sheetcarton_by_client(client_id: int, service: SheetCartonService = Depends(get_service)):
    return service.get_by_client_id(client_id)


@router.delete("/{sheetcarton_id}")
async def delete_sheet_carton(sheetcarton_id: int, service: SheetCartonService = Depends(get_service),current_admin=Depends(get_current_admin),):
    return service.delete(sheetcarton_id)
