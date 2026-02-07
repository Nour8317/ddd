from typing import List
from domains.client.models.client import ClientAccount
from typing import Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session
from domains.items.models.flut import Flut
from domains.items.models.rolls import Rolls
from domains.items.schemas.rolls import RollWithFlutesCreate
from domains.job_order.models.job_order import JobOrder
from sqlalchemy.orm import joinedload
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.items.models.order_steps import OrderStep


class RollsRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Rolls).all()
    
    def get_by_id(self, roll_id: int) -> Optional[Rolls]:
        return self.db.query(Rolls).filter(Rolls.id == roll_id).first()

    def get_by_client_id(self, client_id: int) -> list[Rolls]:
        return self.db.query(Rolls).filter(Rolls.client_id == client_id).all()

    def get_clients(self):
        return(
            self.db.query(ClientAccount)
            .join(Rolls, Rolls.client_id == ClientAccount.id)
            .distinct()
            .all()
        )
    
    def get_job_orders(self, roll_id: int) -> list[JobOrder]:
        return (
            self.db.query(JobOrder)
            .options(
                joinedload(JobOrder.clients), 
                joinedload(JobOrder.rolls).joinedload(JobOrderRolls.roll)  
            )
            .join(JobOrderRolls, JobOrder.id == JobOrderRolls.job_order_id)
            .filter(JobOrderRolls.roll_id == roll_id)
            .all()
        )


    def delete(self, roll: Rolls):
        self.db.delete(roll)
        self.db.commit()
   
    
    def update_flutes(self, roll_id: int, flutes: List[dict]):
        existing = {
            f.id: f
            for f in self.db.query(Flut).filter(Flut.roll_id == roll_id).all()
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

    def update_steps(self, roll_id: int, steps: list[dict]):
        existing = {
            s.id: s
            for s in self.db.query(OrderStep).filter(OrderStep.roll_id == roll_id).all()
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
    
    def update(self, roll: Rolls, roll_data: RollWithFlutesCreate) -> Rolls:
        roll.client_id = roll_data.client_id
        roll.item_name = roll_data.item_name
        roll.form_id = roll_data.form_id
        roll.roll_width = roll_data.roll_width
        roll.notes = roll_data.notes
        roll.polygon_type = roll_data.polygon_type
        roll.polygon_category = roll_data.polygon_category
        roll.expected_weight = roll_data.expected_weight
        roll.ton_price = roll_data.ton_price
        roll.cost = roll_data.cost
        roll.currency = roll_data.currency
        roll.accounting_currency_account_id = roll_data.accounting_currency_account_id

        if roll_data.flutes is not None:
            flutes_dicts = [f.dict() for f in roll_data.flutes]
            if flutes_dicts: 
                roll.gsm = self.calculate_gsm(flutes_dicts, roll_data.polygon_type)
            self.update_flutes(roll.id, flutes_dicts)

        if roll_data.steps is not None:
            steps_dicts = [s.dict() for s in roll_data.steps]
            self.update_steps(roll.id, steps_dicts)

        self.db.commit()
        self.db.refresh(roll)
        return roll

