from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.database import get_db
from domains.inventory.services.tape_summary_service import TapeSummaryService
from domains.inventory.schemas.tape_summary import TapeSummaryOut 
from core.jwt_handler import check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["inventory"]))])

@router.get("/tape-summaries/", response_model=list[TapeSummaryOut])
def read_tape_summaries(db: Session = Depends(get_db)):
    service = TapeSummaryService(db)
    return service.get_all_summaries()

@router.get("/tape-summaries/{summary_id}", response_model=TapeSummaryOut)
def read_tape_summary(summary_id: int, db: Session = Depends(get_db)):
    service = TapeSummaryService(db)
    summary = service.get_summary_by_id(summary_id)
    if not summary:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tape summary not found")
    return summary

@router.patch("/tape-summaries/deduct/", response_model=TapeSummaryOut)
def deduct_tape_summary_quantity_and_weight(summary_id: int, quantity: int, weight: float, db: Session = Depends(get_db)):
    service = TapeSummaryService(db)
    try:
        updated_summary = service.deduct_quantity_and_weight(summary_id, quantity, weight)
        return updated_summary
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))