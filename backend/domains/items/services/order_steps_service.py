from typing import List, Optional
from sqlalchemy.orm import Session
from domains.items.models.order_steps import OrderStep
from domains.items.repositories.order_steps_repository import OrderStepRepository
from domains.items.schemas.order_steps import OrderStepCreate, OrderStepUpdate
from fastapi import HTTPException

class OrderStepService:
    def __init__(self, db: Session):
        self.repo = OrderStepRepository(db)
        self.db = db

    def create_order_steps(self, steps_data: List[OrderStepCreate]) -> List[OrderStep]:
        new_steps = [OrderStep(**step.dict()) for step in steps_data]
        self.db.add_all(new_steps)
        self.db.commit()
        for step in new_steps:
            self.db.refresh(step)
        return new_steps

    def get_order_step(self, step_id: int) -> Optional[OrderStep]:
        return self.repo.get(step_id)
    
    def get_by_item(self, item:str, id:int):
        if(item == "american_box"):
            result = self.db.query(OrderStep).filter(OrderStep.american_box_id == id).all()
        elif(item == "sheet_carton"):
            result = self.db.query(OrderStep).filter(OrderStep.sheet_carton_id == id).all()
        elif(item == "rolls"):
            result = self.db.query(OrderStep).filter(OrderStep.roll_id == id).all()
        else:
            raise HTTPException(status_code=400, detail="enter valid item type american_box, sheet_carton or rolls")
        return result

    def list_order_steps(self) -> List[OrderStep]:
        return self.repo.get_all()

    def update_order_step(self, step_id: int, step_data: OrderStepUpdate) -> Optional[OrderStep]:
        obj = self.repo.get(step_id)
        if not obj:
            return None
        for key, value in step_data.dict(exclude_unset=True).items():
            setattr(obj, key, value)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete_order_step(self, step_id: int) -> bool:
        obj = self.repo.get(step_id)
        if not obj:
            return False
        self.db.delete(obj)
        self.db.commit()
        return True
