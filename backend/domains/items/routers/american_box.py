import json
from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session
from typing import List, Optional
from core.database import get_db
from domains.job_order.models.job_order import JobOrder
from domains.items.models.american_box import AmericanBox
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.services.american_box_service import AmericanBoxService
from domains.client.schemas.client import ClientOut
from sqlalchemy.orm import joinedload
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(prefix="/american_box", dependencies=[Depends(check_any_resource_permission(["job orders", "orders", "client account"]))])

@router.post("/", response_model=AmericanBoxOut)

def create_box(
    client_id: int = Form(...),
    item_name: str = Form(...),
    carton_length: float = Form(...),
    carton_width: float = Form(...),
    carton_height: float = Form(...),
    tounge_dimension: float = Form(...),
    glue_type: Optional[str] = Form(None),
    form_id: Optional[int] = Form(None),  
    polygon_type: Optional[str] = Form(None),
    polygon_category: Optional[str] = Form(None),
    notes: Optional[str] = Form(None),
    cost: Optional[float] = Form(None),
    # currency: Optional[str] = Form(None),
    accounting_currency_account_id: Optional[int] = Form(None),
    expected_weight: Optional[float] = Form(None),
    ton_price: Optional[float] = Form(None),
    flutes: str = Form("[]"),
    steps: str = Form("[]"),
    design: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    service = AmericanBoxService(db)
    flutes_data = json.loads(flutes)
    steps_data = json.loads(steps)

    sheet_length, sheet_width, flap_dimension = service.calculate_auto(
        carton_length, carton_width, carton_height, tounge_dimension, polygon_type
    )

    gsm = service.calculate_gsm(flutes_data, polygon_type) if flutes_data else None
    caluclated_piece_weight = service.calculate_piece_weight(gsm, sheet_length, sheet_width)

    form_obj = None

    return AmericanBoxService(db).create_box_with_file(
        client_id=client_id,
        item_name = item_name,
        carton_length=carton_length,
        carton_width=carton_width,
        carton_height=carton_height,
        tounge_dimension=tounge_dimension,
        glue_type=glue_type,
        form_id=form_id,
        polygon_type=polygon_type,
        polygon_category=polygon_category,
        notes=notes,
        cost=cost,
        expected_weight=expected_weight,
        ton_price=ton_price,
        # currency=currency,
        accounting_currency_account_id=accounting_currency_account_id,
        flutes=flutes_data,
        steps=steps_data,
        design=design,
        sheet_length=sheet_length,
        sheet_width=sheet_width,
        flap_dimension=flap_dimension,
        gsm=gsm,   
        piece_weight=caluclated_piece_weight,
    )

@router.get("/clients", response_model=List[ClientOut])
def get_clients(db: Session = Depends(get_db)):
    service = AmericanBoxService(db)
    return service.get_clients()

@router.get("/{box_id}", response_model=AmericanBoxOut)
async def get_box(box_id: int, db: Session = Depends(get_db)):
    return AmericanBoxService(db).get_box(box_id)

@router.get("/{box_id}/job_orders")
def get_job_orders_for_box(
    box_id: int,
    db: Session = Depends(get_db)
):
    return AmericanBoxService(db).get_job_orders(box_id)


@router.get("/by_client/{client_id}", response_model=list[AmericanBoxOut])
async def get_boxes_by_client(client_id: int, db: Session = Depends(get_db)):
    return AmericanBoxService(db).get_boxes_by_client(client_id)

@router.get("/", response_model=List[AmericanBoxOut])
def get_all_boxes(db: Session = Depends(get_db)):
    return AmericanBoxService(db).repo.get_all()

@router.delete("/{box_id}")
async def delete_box(box_id: int, db: Session = Depends(get_db),current_admin=Depends(get_current_admin)):
    return AmericanBoxService(db).delete_box(box_id)
