from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from domains.job_order.services.job_order_steps_service import JobOrderStepsService
from domains.job_order.schemas.job_order_steps import JobOrderStepCreate, JobOrderStepUpdate, JobOrderStepOut
from core.jwt_handler import get_current_admin, check_any_resource_permission


router = APIRouter(dependencies=[Depends(check_any_resource_permission(["orders", "job order"]))])

@router.post("/", response_model=JobOrderStepOut)
def create_step(step: JobOrderStepCreate, db: Session = Depends(get_db)):
    return JobOrderStepsService(db).create_step(step)

@router.get("/{step_id}", response_model=JobOrderStepOut)
def get_step(step_id: int, db: Session = Depends(get_db)):
    step = JobOrderStepsService(db).get_step(step_id)
    if not step:
        raise HTTPException(status_code=404, detail="Step not found")
    return step

@router.get("/", response_model=list[JobOrderStepOut])
def get_all_steps(db: Session = Depends(get_db)):
    return JobOrderStepsService(db).get_all_steps()

@router.put("/{step_id}", response_model=JobOrderStepOut)
def update_step(step_id: int, step: JobOrderStepUpdate, db: Session = Depends(get_db)):
    updated = JobOrderStepsService(db).update_step(step_id, step)
    if not updated:
        raise HTTPException(status_code=404, detail="Step not found")
    return updated

@router.delete("/{step_id}")
def delete_step(step_id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    success = JobOrderStepsService(db).delete_step(step_id)
    if not success:
        raise HTTPException(status_code=404, detail="Step not found")
    return {"ok": True}
