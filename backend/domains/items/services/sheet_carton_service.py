from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session,joinedload
from pathlib import Path
from datetime import datetime
import shutil, uuid
from typing import Optional, List
from domains.items.models.sheet_carton import SheetCarton
from domains.items.repositories.sheet_carton_repository import SheetCartonRepository

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class SheetCartonService:
    def __init__(self, repo: SheetCartonRepository):
        self.repo = repo

    def create_sheet_carton_with_file(self, **kwargs) -> SheetCarton:
        design: UploadFile = kwargs.get("design")
        flutes = kwargs.pop("flutes", [])
        steps = kwargs.pop("steps", [])
        if design:
            unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
            file_name = f"sheet_carton_{unique_suffix}_{design.filename}"
            file_path = UPLOAD_DIR / file_name

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(design.file, buffer)

            kwargs["design"] = f"uploads/{file_name}"
        else:
            kwargs["design"] = None

        new_sheet = SheetCarton(**kwargs)
        self.repo.db.add(new_sheet)
        self.repo.db.commit()
        self.repo.db.refresh(new_sheet)

        if flutes:
            self.repo.add_flutes(new_sheet.id, flutes)
            self.repo.db.refresh(new_sheet)

        if steps:
            self.repo.add_steps(new_sheet.id, steps)

        new_sheet = (
            self.repo.db.query(SheetCarton)
            .options(joinedload(SheetCarton.flutes), joinedload(SheetCarton.order_steps))
            .filter(SheetCarton.id == new_sheet.id)
            .first()
        )
        return new_sheet

    # def update_sheet_carton_with_file(self, sheet_id: int, **kwargs) -> SheetCarton:
    #     sheet = self.repo.get_by_id(sheet_id)
    #     if not sheet:
    #         raise HTTPException(status_code=404, detail="SheetCarton not found")

    #     flutes = kwargs.pop("flutes", None)
    #     steps = kwargs.pop("steps", None)

    #     design: UploadFile = kwargs.get("design")
    #     if design:
    #         if sheet.design:
    #             old_file = UPLOAD_DIR / Path(sheet.design).name
    #             if old_file.exists():
    #                 old_file.unlink()

    #         unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
    #         file_name = f"sheet_carton_{unique_suffix}_{design.filename}"
    #         file_path = UPLOAD_DIR / file_name

    #         with open(file_path, "wb") as buffer:
    #             shutil.copyfileobj(design.file, buffer)

    #         sheet.design = f"{file_name}"


    #     for field, value in kwargs.items():
    #         if hasattr(sheet, field) and field != "design":
    #             setattr(sheet, field, value)

    #     if flutes is not None:
    #         self.repo.update_flutes(sheet_id, flutes)

    #     if steps is not None:
    #         self.repo.update_steps(sheet_id, steps)

    #     self.repo.db.commit()
    #     self.repo.db.refresh(sheet)

    #     return sheet


    def get_by_id(self, sheet_id: int) -> SheetCarton:
        sheet = (
            self.repo.db.query(SheetCarton)
            .options(
                joinedload(SheetCarton.flutes),
                joinedload(SheetCarton.order_steps),
                joinedload(SheetCarton.form),
                joinedload(SheetCarton.currency_account)
            )
            .filter(SheetCarton.id == sheet_id)
            .first()
        )

        if not sheet:
            raise HTTPException(status_code=404, detail="sheet carton not found")
        currency_account_dict = None
        if sheet.currency_account:

            currency_account_dict = {
                "id": sheet.currency_account.id,
                "accounting_id": sheet.currency_account.accounting_id,
                "currency": sheet.currency_account.currency,
                "created_at": sheet.currency_account.created_at,
                "updated_at": sheet.currency_account.updated_at,
                "client_id": sheet.currency_account.client_id,
                "outstanding_balance": sheet.currency_account.outstanding_balance,
                "amount_paid": sheet.currency_account.amount_paid,
            }

        sheet_dict = sheet.__dict__.copy()
        sheet_dict["currency_account"] = currency_account_dict

        sheet_dict.pop("_sa_instance_state", None)

        return sheet_dict

    def get_all(self) -> List[SheetCarton]:
        return self.repo.get_all()

    def get_by_client_id(self, client_id: int) -> List[SheetCarton]:
        return self.repo.get_by_client(client_id)

    def get_clients(self):
        return self.repo.get_clients()

    def get_job_orders(self, carton_id: int):
        job_orders = self.repo.get_job_orders(carton_id)
        if not job_orders:
            raise HTTPException(status_code=404, detail="No job orders found for this Sheet Carton")
        return job_orders
    

    def calculate_gsm(self, flutes: list, polygon_type: Optional[str]) -> float:
        n_fluts = len(flutes)

        if polygon_type.lower() == "single":
            if n_fluts != 3:
                raise HTTPException(status_code=400, detail="Single polygon type must have exactly 3 flutes.")
            return flutes[0]["weight"] + (flutes[1]["weight"] * 1.4) + flutes[2]["weight"]

        elif polygon_type.lower() == "double 4":
            if n_fluts != 4:
                raise HTTPException(status_code=400, detail="Double 4 polygon type must have exactly 4 flutes.")
            return flutes[0]["weight"] + (flutes[1]["weight"] * 1.4) + flutes[2]["weight"] + (flutes[3]["weight"] * 1.4)

        elif polygon_type.lower() == "double 5":
            if n_fluts != 5:
                raise HTTPException(status_code=400, detail="Double 5 polygon type must have exactly 5 flutes.")
            return flutes[0]["weight"] + (flutes[1]["weight"] * 1.4) + flutes[2]["weight"] + (flutes[3]["weight"] * 1.4) + flutes[4]["weight"]
        
        else:
            raise HTTPException(status_code=400, detail="Invalid polygon type.")
        
    def calculate_piece_weight(self, gsm: Optional[float], sheet_length: float, sheet_width: float) -> Optional[float]:
        if gsm is None:
            return None
        return gsm * (sheet_length/100) * (sheet_width/100)


    def delete(self, sheet_id: int):
        sheet = self.repo.get_by_id(sheet_id)
        if not sheet:
            raise HTTPException(status_code=404, detail="SheetCarton not found")
        
        if sheet.design:
            file_path = BASE_DIR / "static" / sheet.design

            try:
                if file_path.exists():
                    file_path.unlink()  
            except Exception as e:
                raise HTTPException(
                    status_code=500,
                    detail=f"Failed to delete sheet carton file: {str(e)}"
                )
        self.repo.delete(sheet)
        return {"detail": "Deleted successfully"}

