from sqlalchemy.orm import Session, joinedload
from domains.job_order.models.job_order import JobOrder
from domains.items.models.order_steps import OrderStep
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.flut import Flut
from typing import List
from domains.client.schemas.client import ClientOut
from domains.client.models.client import ClientAccount
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton

class SheetCartonRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, sheet_carton_data: dict) -> SheetCarton:
        sheet_carton = SheetCarton(**sheet_carton_data)
        self.db.add(sheet_carton)
        self.db.commit()
        self.db.refresh(sheet_carton)
        return sheet_carton

    def add_flutes(self, sheet_carton_id: int, flutes_data: List[dict]):
        for f in flutes_data:
            self.db.add(Flut(**f, sheet_carton_id=sheet_carton_id))
        self.db.commit()

    def add_steps(self, sheet_id: int, steps: list[dict]):
        for step in steps:
            step.pop("sheet_carton_id", None)
            new_step = OrderStep(**step, sheet_carton_id=sheet_id)
            self.db.add(new_step)
        self.db.commit()

    def get_all(self) -> List[SheetCarton]:
        return self.db.query(SheetCarton).all()

    def get_clients(self) -> List[ClientOut]:
        return (
            self.db.query(ClientAccount)
            .join(SheetCarton, ClientAccount.id == SheetCarton.client_id)
            .distinct()
            .all()
        )

    def get_by_id(self, sheet_id: int) -> SheetCarton | None:
        return self.db.query(SheetCarton).filter(SheetCarton.id == sheet_id).first()
    
    def get_by_client(self, client_id: int) -> List[SheetCarton]:
        return self.db.query(SheetCarton).filter(SheetCarton.client_id == client_id).all()
    
    def get_job_orders(self, sheet_id: int) -> list[JobOrder]:
        return (
            self.db.query(JobOrder)
            .options(
                joinedload(JobOrder.clients), 
                joinedload(JobOrder.sheet_cartons).joinedload(JobOrderSheetCarton.sheet_carton)  
            )
            .join(JobOrderSheetCarton, JobOrder.id == JobOrderSheetCarton.job_order_id)
            .filter(JobOrderSheetCarton.sheet_carton_id == sheet_id)
            .all()
        )

    def update_flutes(self, sheet_id: int, flutes_data: List[dict]):
        existing = {
            f.id: f
            for f in self.db.query(Flut).filter(Flut.sheet_carton_id == sheet_id).all()
        }

        for f in flutes_data:
            flute_id = f.get("id")
            if not flute_id:
                continue 

            if flute_id in existing:
                flute_obj = existing[flute_id]

                for key, value in f.items():
                    if key == "id":
                        continue
                    setattr(flute_obj, key, value)

        self.db.commit()

    def update_steps(self, sheet_id: int, steps_data: List[dict]):
        existing = {
            s.id: s
            for s in self.db.query(OrderStep).filter(OrderStep.sheet_carton_id == sheet_id).all()
        }

        for s in steps_data:
            step_id = s.get("id")
            if not step_id:
                continue 

            if step_id in existing:
                step_obj = existing[step_id]

                for key, value in s.items():
                    if key == "id":
                        continue
                    setattr(step_obj, key, value)

        self.db.commit()
    

    def update(self, sheet: SheetCarton):
        self.db.commit()
        self.db.refresh(sheet)
        return sheet

    def delete(self, sheet: SheetCarton):
        self.db.delete(sheet)
        self.db.commit()
