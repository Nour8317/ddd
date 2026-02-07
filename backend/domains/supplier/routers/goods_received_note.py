from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from core.jwt_handler import check_any_resource_permission, get_current_admin
from core.database import get_db
from domains.employee.models.employee import Employee
from domains.supplier.services.goods_received_note_service import GoodsReceivedNoteService
from domains.supplier.schemas.goods_received_note import (
    GoodsReceivedNoteCreate,
    GoodsReceivedNoteUpdate,
    GoodsReceivedNoteResponse,
)

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["job order", "orders", "inventory"]))])

@router.get("/", response_model=List[GoodsReceivedNoteResponse])
def get_all(db: Session = Depends(get_db)):
    return GoodsReceivedNoteService(db).get_all()

@router.get("/tapes-GRN/{id}")
def get_tapes_grn_by_id(id: int, db: Session = Depends(get_db)):
    return GoodsReceivedNoteService(db).get_tapes_GRN_by_id(id)

@router.get("/tapes-GRN", response_model=List[GoodsReceivedNoteResponse])
def get_all_tapes_grn(db: Session = Depends(get_db)):
    return GoodsReceivedNoteService(db).get_tapes_GRN()


@router.get("/{id}", response_model=GoodsReceivedNoteResponse)
def get_one(id: int, db: Session = Depends(get_db)):
    return GoodsReceivedNoteService(db).get(id)

@router.post("/", response_model=GoodsReceivedNoteResponse)
def create(note: GoodsReceivedNoteCreate, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["job order", "orders", "inventory"]))):
    return GoodsReceivedNoteService(db).create(note, current_user.id)

@router.put("/{id}", response_model=GoodsReceivedNoteResponse)
def update(id: int, note: GoodsReceivedNoteUpdate, db: Session = Depends(get_db)):
    return GoodsReceivedNoteService(db).update(id, note)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db), current_admin: Employee = Depends(get_current_admin)):
    return {"deleted": GoodsReceivedNoteService(db).delete(id)}
