from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from sqlalchemy.orm import Session
from core.jwt_handler import get_current_admin,check_any_resource_permission
from core.database import get_db
from domains.admin.services.form_service import FormService
from domains.admin.schemas.form import FormCreate, FormOut, FormUpdate
from fastapi import UploadFile, File, Form as FastAPIForm
from domains.employee.models.employee import Employee


router = APIRouter()

def get_service(db: Session = Depends(get_db)):
    return FormService(db)

@router.post("/", response_model=FormOut)
def create_form(
    form_number: str = FastAPIForm(...),
    item_name: str = FastAPIForm(...),
    dimensions: str = FastAPIForm(...),
    file: Optional[UploadFile] = File(default=None),
    db: Session = Depends(get_db),
    # current_admin: Employee = Depends(get_current_admin)
    dependencies=[Depends(check_any_resource_permission(["form inventory", "inventory"]))]
):
    service = FormService(db)
    try:
        new_form = service.create_form(form_number, item_name, dimensions, file)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {
        "id": new_form.id,
        "form_number": new_form.form_number,
        "form_design": new_form.form_design,
        "design_file": new_form.design_file,
        "item_name": new_form.item_name,
        "dimensions": new_form.dimensions
    }


@router.get("/{form_id}", response_model=FormOut)
def get_form(
    form_id: int, 
    service: FormService = Depends(get_service),  
      
):
    form = service.get_form(form_id)
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")
    return form

@router.patch("/{form_id}/design", response_model=FormOut)
def upload_form_design(
    form_id: int,
    file: UploadFile = File(...),
    service: FormService = Depends(get_service),
    dependencies=[Depends(check_any_resource_permission(["form inventory", "inventory"]))]
):
    try:
        updated = service.upload_design_file(form_id, file)
        if not updated:
            raise HTTPException(status_code=404, detail="Form not found")
        return updated
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/", response_model=List[FormOut])
def list_forms(
    service: FormService = Depends(get_service), 
      
):
    return service.list_forms()

@router.put("/{form_id}", response_model=FormOut)
def update_form(
    form_id: int, 
    form_in: FormUpdate, 
    service: FormService = Depends(get_service),  
      
):
    updated = service.update_form(form_id, form_in.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Form not found")
    return updated

@router.delete("/{form_id}", response_model=dict)
def delete_form(
    form_id: int, 
    service: FormService = Depends(get_service),  
    current_admin: Employee = Depends(get_current_admin)  
):
    deleted = service.delete_form(form_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Form not found")
    return {"success": True}


