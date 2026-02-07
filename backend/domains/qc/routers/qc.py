from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.qc.services.qc_service import QCService
from domains.qc.schemas.qc import QCResponse, QCCreate, QCUpdate
from core.jwt_handler import get_current_admin, check_any_resource_permission

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["QC"]))])

@router.get("/", response_model=List[QCResponse])
def get_all_qcs(db: Session = Depends(get_db)):
    return QCService(db).get_all()

@router.get("/{qc_id}", response_model=QCResponse)
def get_qc(qc_id: int, db: Session = Depends(get_db)):
    return QCService(db).get_by_id(qc_id)

@router.post("/", response_model=QCResponse, status_code=status.HTTP_201_CREATED)
def create_qc(qc_data: QCCreate, db: Session = Depends(get_db)):
    return QCService(db).create(qc_data)

@router.put("/{qc_id}", response_model=QCResponse)
def update_qc(qc_id: int, qc_data: QCUpdate, db: Session = Depends(get_db), dependent=Depends(get_current_admin)):
    return QCService(db).update(qc_id, qc_data)

@router.delete("/{qc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_qc(qc_id: int, db: Session = Depends(get_db), dependent=Depends(get_current_admin)):
    QCService(db).delete(qc_id)
    return {"message": "QC deleted successfully"}
