from typing import Optional
import shutil, uuid
from datetime import datetime
from pathlib import Path
from fastapi import UploadFile, HTTPException
from sqlalchemy.orm import Session,joinedload
from domains.items.models.american_box import AmericanBox
from domains.items.schemas.american_box import AmericanBoxCreate
from domains.items.repositories.american_box_repository import AmericanBoxRepository
from domains.customer.models.currency_accounts import CurrencyAccount

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


class AmericanBoxService:
    def __init__(self, db: Session):
        self.repo = AmericanBoxRepository(db)

    def create_box(self, data: AmericanBoxCreate) -> AmericanBox:
        new_box = AmericanBox(**data.dict(exclude={"flutes"}))
        self.repo.db.add(new_box)
        self.repo.db.commit()
        self.repo.db.refresh(new_box)

        if data.flutes:
            self.repo.add_flutes(new_box.id, [flute.dict() for flute in data.flutes])
            self.repo.db.refresh(new_box)

        return new_box

    def calculate_auto(self, carton_length: float, carton_width: float, carton_height: float, tounge_dimension: float, polygon_type: Optional[str]):
        sheet_length = (carton_length + carton_width) * 2 + tounge_dimension
        if polygon_type.lower() == "single":
            sheet_width = carton_height + carton_width
            flap_dimension = carton_width / 2
        elif polygon_type.lower() in ["double 4", "double 5"]:
            sheet_width = (carton_width + carton_height) + 4
            flap_dimension = carton_width / 2 + 2
        else:
            sheet_width = None
            flap_dimension = None
        
        return sheet_length, sheet_width, flap_dimension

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


    def get_clients(self):
        clients = self.repo.get_clients()
        return clients

    def get_box(self, box_id: int) -> dict:
        box = (
            self.repo.db.query(AmericanBox)
            .options(
                joinedload(AmericanBox.flutes),
                joinedload(AmericanBox.order_steps),
                joinedload(AmericanBox.form),
                joinedload(AmericanBox.currency_account)
            )
            .filter(AmericanBox.id == box_id)
            .first()
        )

        if not box:
            raise HTTPException(status_code=404, detail="American box not found")
        currency_account_dict = None
        if box.currency_account:

            currency_account_dict = {
                "id": box.currency_account.id,
                "accounting_id": box.currency_account.accounting_id,
                "currency": box.currency_account.currency,
                "created_at": box.currency_account.created_at,
                "updated_at": box.currency_account.updated_at,
                "client_id": box.currency_account.client_id,
                "outstanding_balance": box.currency_account.outstanding_balance,
                "amount_paid": box.currency_account.amount_paid,
            }

        box_dict = box.__dict__.copy()
        box_dict["currency_account"] = currency_account_dict

        box_dict.pop("_sa_instance_state", None)

        return box_dict

    
    def get_boxes_by_client(self, client_id: int) -> list[AmericanBox]:
        boxes = (
            self.repo.db.query(AmericanBox)
            .options(
                joinedload(AmericanBox.flutes),
                joinedload(AmericanBox.order_steps),
                joinedload(AmericanBox.form)  
            )
            .filter(AmericanBox.client_id == client_id)
            .all()
        )
        
        if not boxes:
            raise HTTPException(status_code=400, detail="American box not found")
        return boxes
    
    def update_waste(self, box_id: int, waste: float) -> AmericanBox:
        box = self.repo.update_waste(box_id, waste)
        if not box:
            raise HTTPException(status_code=400, detail="American box not found")
        return box

    def update_box(self, box_id: int, **kwargs) -> AmericanBox:
        box = self.repo.get(box_id)
        if not box:
            raise HTTPException(status_code=400, detail="American box not found")

        carton_length = kwargs.get("carton_length")
        carton_width = kwargs.get("carton_width")
        carton_height = kwargs.get("carton_height")
        tounge_dimension = kwargs.get("tounge_dimension")
        polygon_type = kwargs.get("polygon_type")

        if carton_length and carton_width and tounge_dimension:
            box.sheet_length = (carton_length + carton_width) * 2 + tounge_dimension

        if polygon_type == "single":
            if carton_height and carton_width:
                box.sheet_width = carton_height + carton_width
                box.flap_dimension = carton_width / 2

        elif polygon_type in ["double 4", "double 5"]:
            if carton_height and carton_width:
                box.sheet_width = (carton_width + carton_height) + 4
                box.flap_dimension = carton_width / 2 + 2

        else:
            box.sheet_width = None
            box.flap_dimension = None

        design: UploadFile = kwargs.get("design")
        if design:
            if box.design:
                old_path = UPLOAD_DIR / Path(box.design).name
                if old_path.exists():
                    old_path.unlink()

            unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
            file_name = f"american_box_{unique_suffix}_{design.filename}"
            file_path = UPLOAD_DIR / file_name

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(design.file, buffer)

            box.design = f"uploads/{file_name}"

        if "accounting_currency_account_id" in kwargs:
            acc_id = kwargs["accounting_currency_account_id"]

            if acc_id is not None:
                currency_account = (
                    self.repo.db.query(CurrencyAccount)
                    .filter_by(id=acc_id)
                    .first()
                )
                if not currency_account:
                    raise HTTPException(status_code=404, detail="Currency account not found")

                box.accounting_currency_account_id = currency_account.id

        if "flutes" in kwargs:
            flutes = kwargs["flutes"]
            if flutes:
                self.repo.update_flutes(box_id, flutes)

        if "steps" in kwargs:
            steps = kwargs["steps"]
            if steps:
                self.repo.update_steps(box_id, steps)


        if "accounting_currency_account_id" in kwargs:
            acc_id = kwargs["accounting_currency_account_id"]

            if acc_id is not None:
                currency_account = (
                    self.repo.db.query(CurrencyAccount)
                    .filter_by(id=acc_id)
                    .first()
                )
                if not currency_account:
                    raise HTTPException(status_code=404, detail="Currency account not found")

                box.accounting_currency_account_id = currency_account.id

        if "flutes" in kwargs:
            flutes = kwargs["flutes"]
            if flutes:
                self.repo.update_flutes(box_id, flutes)

        if "steps" in kwargs:
            steps = kwargs["steps"]
            if steps:
                self.repo.update_steps(box_id, steps)


        for field, value in kwargs.items():
            if field in ["design", "accounting_currency_account_id"]:
                continue
            if isinstance(value, dict):
                continue

            if isinstance(value, list) and value and isinstance(value[0], dict):
                continue

            if hasattr(box, field):
                setattr(box, field, value)

        self.repo.db.commit()
        self.repo.db.refresh(box)

        return box


    def delete_box(self, box_id: int):
        box = self.repo.get(box_id)
        if not box:
            raise HTTPException(status_code=400, detail="American box not found")
        if box.design:
            file_path = BASE_DIR / "static" / box.design

            try:
                if file_path.exists():
                    file_path.unlink()  
            except Exception as e:
                raise HTTPException(
                    status_code=500,
                    detail=f"Failed to delete american box file: {str(e)}"
                )
        self.repo.delete(box_id)
        return {"detail": "American box deleted successfully"}


    def create_box_with_file(self, **kwargs) -> AmericanBox:
        design: UploadFile = kwargs.get("design")
        flutes = kwargs.pop("flutes", [])
        steps = kwargs.pop("steps", [])

        if design:
            unique_suffix = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}"
            file_name = f"american_box_{unique_suffix}_{design.filename}"
            file_path = UPLOAD_DIR / file_name   

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(design.file, buffer)

            kwargs["design"] = f"uploads/{file_name}"   
        else:
            kwargs["design"] = None

        new_box = AmericanBox(**kwargs)
        new_box = self.repo.add(new_box)

        if flutes:
            self.repo.add_flutes(new_box.id, flutes)
            self.repo.db.refresh(new_box)

        if steps:
            self.repo.add_steps(new_box.id, steps)

        new_box = (
            self.repo.db.query(AmericanBox)
            .options(joinedload(AmericanBox.flutes), joinedload(AmericanBox.order_steps))
            .filter(AmericanBox.id == new_box.id)
            .first()
        )

        return new_box

    
    def get_job_orders(self, box_id: int):
        job_orders = self.repo.get_job_orders(box_id)
        if not job_orders:
            raise HTTPException(status_code=400, detail="No job orders found for this American Box")
        return job_orders


