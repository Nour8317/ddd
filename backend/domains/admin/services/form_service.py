from typing import List, Optional
from pathlib import Path
from sqlalchemy.orm import Session
from domains.admin.models.forms import Form
from domains.admin.repositories.form_repository import FormRepository
import os, uuid
from datetime import datetime
from domains.admin.models import Form


BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "forms"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class FormService:
    def __init__(self, db: Session):
        self.db = db   
        self.repo = FormRepository(db)

    def create_form(self, form_number: int, item_name:str, dimensions:str, file=None):
        file_path = None
        stored_file_name = None  

        if file:
            # if not file.filename.endswith(".pdf"):
            #     raise ValueError("Only PDF files are allowed")

            unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
            original_name = os.path.splitext(file.filename)[0]
            extension = os.path.splitext(file.filename)[1]
            stored_file_name = f"{original_name}_{unique_suffix}{extension}"

            file_path = os.path.join(UPLOAD_DIR, stored_file_name)
            with open(file_path, "wb") as f:
                f.write(file.file.read())

        new_form = Form(
            form_number=form_number,
            design_file=f"forms/{stored_file_name}" if stored_file_name else None,
            item_name = item_name,
            dimensions = dimensions
        )
        self.db.add(new_form)
        self.db.commit()
        self.db.refresh(new_form)
        return new_form

    def get_form(self, form_id: int) -> Optional[Form]:
        return self.repo.get(form_id)

    def list_forms(self) -> List[Form]:
        return self.repo.get_all()

    def update_form(self, form_id: int, data: dict) -> Optional[Form]:
        obj = self.repo.get(form_id)
        if not obj:
            return None
        for key, value in data.items():
            setattr(obj, key, value)
        self.repo.db.commit()
        self.repo.db.refresh(obj)
        return obj

    def delete_form(self, form_id: int) -> bool:
        obj = self.repo.get(form_id)
        if not obj:
            return False
        self.repo.db.delete(obj)
        self.repo.db.commit()
        return True

    def upload_design_file(self, form_id: int, file) -> Optional[Form]:
        form = self.repo.get(form_id)
        if not form:
            return None

        unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
        original_name = os.path.splitext(file.filename)[0]
        extension = os.path.splitext(file.filename)[1]
        stored_file_name = f"{original_name}_{unique_suffix}{extension}"

        file_path = os.path.join(UPLOAD_DIR, stored_file_name)
        with open(file_path, "wb") as f:
            f.write(file.file.read())

        form.design_file = f"forms/{stored_file_name}"
        self.repo.db.commit()
        self.repo.db.refresh(form)
        return form
