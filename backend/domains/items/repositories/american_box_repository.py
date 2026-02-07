from sqlalchemy.orm import Session
from typing import List, Optional
from domains.items.models.american_box import AmericanBox
from domains.items.models.flut import Flut
from domains.job_order.models.job_order import JobOrder
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox  
from domains.items.models.order_steps import OrderStep
from shared.base import BaseRepository
from domains.client.models.client import ClientAccount
from sqlalchemy.orm import joinedload

class AmericanBoxRepository(BaseRepository[AmericanBox]):
    def __init__(self, db: Session):
        super().__init__(AmericanBox, db)
    
    def add(self, box: AmericanBox):
        self.db.add(box)
        self.db.commit()
        self.db.refresh(box)
        return box
    
    def add_steps(self, box_id: int, steps: list[dict]):
        for step in steps:
            step.pop("american_box_id", None)
            new_step = OrderStep(**step, american_box_id=box_id)
            self.db.add(new_step)
        self.db.commit()
    
    def add_flutes(self, box_id: int, flutes: List[dict]):
        for flute in flutes:
            new_flute = Flut(**flute, american_box_id=box_id)
            self.db.add(new_flute)
        self.db.commit()
    
    def update_waste(self, box_id: int, waste: float) -> Optional[AmericanBox]:
        box = self.db.query(AmericanBox).filter(AmericanBox.id == box_id).first()
        if not box:
            return None
        box.waste_weight = waste
        self.db.commit()
        self.db.refresh(box)
        return box
    
    def update_flutes(self, box_id: int, flutes: List[dict]):
        existing = {
            f.id: f
            for f in self.db.query(Flut).filter(Flut.american_box_id == box_id).all()
        }

        for f in flutes:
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

    def update_steps(self, box_id: int, steps: list[dict]):
        existing = {
            s.id: s
            for s in self.db.query(OrderStep).filter(OrderStep.american_box_id == box_id).all()
        }

        for step in steps:
            step_id = step.get("id")
            if not step_id:
                continue

            if step_id in existing:
                step_obj = existing[step_id]

                for key, value in step.items():
                    if key == "id":
                        continue
                    setattr(step_obj, key, value)

        self.db.commit()

    
    def get_clients(self):
        return (
            self.db.query(ClientAccount)
            .join(AmericanBox, ClientAccount.id == AmericanBox.client_id)
            .distinct()
            .all()
        )
    
    def get_by_client(self, client_id: int) -> List[AmericanBox]:
        return self.db.query(AmericanBox).filter(AmericanBox.client_id == client_id).all()
    
    def get_job_orders(self, box_id: int) -> list[JobOrder]:
        return (
            self.db.query(JobOrder)
            .options(
                joinedload(JobOrder.clients), 
                joinedload(JobOrder.american_boxes).joinedload(JobOrderAmericanBox.american_box)  
            )
            .join(JobOrderAmericanBox, JobOrder.id == JobOrderAmericanBox.job_order_id)
            .filter(JobOrderAmericanBox.american_box_id == box_id)
            .all()
        )
