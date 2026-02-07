from typing import Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session, joinedload
from domains.items.repositories.rolls_repository import RollsRepository
from domains.items.schemas.rolls import RollWithFlutesCreate
from domains.items.models.rolls import Rolls
from domains.items.models.flut import Flut
from domains.items.models.order_steps import OrderStep


class RollsService:
    def __init__(self, db: Session):
        self.repo = RollsRepository(db)
        self.db = db


    def calculate_gsm(self, flutes: list, polygon_type: Optional[str]) -> float:
        n_fluts = len(flutes)

        if polygon_type.lower() == "single":
            if n_fluts != 2:
                raise HTTPException(status_code=400, detail="Single polygon type must have exactly 2 flutes.")
            return flutes[0]["weight"] + (flutes[1]["weight"] * 1.4)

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

    def create_with_flutes(self, roll_data: RollWithFlutesCreate):
        gsm = self.calculate_gsm([f.dict() for f in roll_data.flutes], roll_data.polygon_type)
        db_roll = Rolls(
            client_id=roll_data.client_id,
            item_name=roll_data.item_name, 
            form_id=roll_data.form_id,  
            roll_width=roll_data.roll_width,
            notes=roll_data.notes,
            polygon_type=roll_data.polygon_type,
            polygon_category=roll_data.polygon_category,
            # form_id=roll_data.form_id,
            expected_weight=roll_data.expected_weight,
            ton_price=roll_data.ton_price,
            cost=roll_data.cost,
            currency=roll_data.currency,
            accounting_currency_account_id=roll_data.accounting_currency_account_id,
            gsm=gsm,   
        )
        self.db.add(db_roll)
        self.db.commit()
        self.db.refresh(db_roll)

        for f in roll_data.flutes:
            db_flut = Flut(**f.dict(), roll_id=db_roll.id)
            self.db.add(db_flut)

        for s in roll_data.steps:
            step_data = s.dict()
            step_data.pop("roll_id", None) 
            db_step = OrderStep(**step_data, roll_id=db_roll.id)
            self.db.add(db_step)


        self.db.commit()
        self.db.refresh(db_roll)
        return db_roll

    def get_all(self):
        return self.repo.get_all()

    
    def get_by_id(self, roll_id: int) -> Rolls:
        roll = (
            self.repo.db.query(Rolls)
            .options(
                joinedload(Rolls.flutes),
                joinedload(Rolls.order_steps),
                joinedload(Rolls.form),
                joinedload(Rolls.currency_account)
            )
            .filter(Rolls.id == roll_id)
            .first()
        )

        if not roll:
            raise HTTPException(status_code=404, detail="sheet carton not found")
        currency_account_dict = None
        if roll.currency_account:

            currency_account_dict = {
                "id": roll.currency_account.id,
                "accounting_id": roll.currency_account.accounting_id,
                "currency": roll.currency_account.currency,
                "created_at": roll.currency_account.created_at,
                "updated_at": roll.currency_account.updated_at,
                "client_id": roll.currency_account.client_id,
                "outstanding_balance": roll.currency_account.outstanding_balance,
                "amount_paid": roll.currency_account.amount_paid,
            }

        roll_dict = roll.__dict__.copy()
        roll_dict["currency_account"] = currency_account_dict

        roll_dict.pop("_sa_instance_state", None)

        return roll_dict
    
    def get_by_client_id(self, client_id: int):
        rolls = self.repo.get_by_client_id(client_id)
        if not rolls:
            raise HTTPException(status_code=400, detail="No rolls found for this client")
        return rolls
    
    def get_clients(self):
        return self.repo.get_clients()
    
    def get_job_orders(self, carton_id: int):
        job_orders = self.repo.get_job_orders(carton_id)
        if not job_orders:
            raise HTTPException(status_code=404, detail="No job orders found for this roll")
        return job_orders
    
    
    def delete(self, roll_id: int):
        roll = self.repo.get_by_id(roll_id)
        if not roll:
            raise HTTPException(status_code=400, detail="Roll not found")
        self.repo.delete(roll)
        return {"detail": "Deleted successfully"}

    # def update(self, roll_id: int, roll_data: RollWithFlutesCreate):
    #     roll = self.repo.get_by_id(roll_id)
    #     if not roll:
    #         raise HTTPException(status_code=400, detail="Roll not found")
    #     return self.repo.update(roll, roll_data)

    # def update_waste(self, roll_id: int, waste: float):
    #     roll = self.repo.get_by_id(roll_id)
    #     if not roll:
    #         raise HTTPException(status_code=400, detail="Roll not found")
    #     return self.repo.update_waste(roll, waste)
