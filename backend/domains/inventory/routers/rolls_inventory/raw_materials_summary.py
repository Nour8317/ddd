from http.client import HTTPException
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.inventory.schemas.raw_materials_summary import RawMaterialsSummaryResponse
from domains.inventory.services.raw_materials_summary_service import RawMaterialsSummaryService
from core.jwt_handler import check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory", "job order", "orders"]))])

@router.get("/", response_model=List[RawMaterialsSummaryResponse])
def get_all(db: Session = Depends(get_db)):
    return RawMaterialsSummaryService(db).get_all()

@router.get("/{summary_id}", response_model=RawMaterialsSummaryResponse)
def get_by_id(summary_id: int, db: Session = Depends(get_db)):
    summary = RawMaterialsSummaryService(db).get_by_id(summary_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Summary not found")
    return summary
