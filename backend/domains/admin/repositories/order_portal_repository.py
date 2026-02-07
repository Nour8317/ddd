from shared.base import BaseRepository
from domains.admin.models.order_portal import OrderPortal
from sqlalchemy.orm import joinedload
from domains.items.models.american_box import AmericanBox
from domains.items.models.sheet_carton import SheetCarton
from domains.items.models.rolls import Rolls

class OrderPortalRepository(BaseRepository[OrderPortal]):
    def __init__(self, db):
        super().__init__(OrderPortal, db)
    
    def get_pending_orders(self):
        return (
            self.db.query(OrderPortal).options(
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.flutes),
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.order_steps),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.flutes),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.order_steps),
                joinedload(OrderPortal.rolls).joinedload(Rolls.flutes),
                joinedload(OrderPortal.rolls).joinedload(Rolls.order_steps), 
            ).filter(OrderPortal.status == "pending").all()
        )
    
    def get_ordered_orders(self):
        return (
            self.db.query(OrderPortal).options(
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.flutes),
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.order_steps),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.flutes),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.order_steps),
                joinedload(OrderPortal.rolls).joinedload(Rolls.flutes),
                joinedload(OrderPortal.rolls).joinedload(Rolls.order_steps), 
            ).filter(OrderPortal.status == "Ordered").all()
        )
    
    def get_in_progress_orders(self):
        return (
            self.db.query(OrderPortal).options(
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.flutes),
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.order_steps),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.flutes),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.order_steps),
                joinedload(OrderPortal.rolls).joinedload(Rolls.flutes),
                joinedload(OrderPortal.rolls).joinedload(Rolls.order_steps), 
            ).filter(OrderPortal.status == "in progress").all()
        )
    
    def get_all_orders(self):
        return (
            self.db.query(OrderPortal).options(
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.flutes),
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.order_steps),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.flutes),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.order_steps),
                joinedload(OrderPortal.rolls).joinedload(Rolls.flutes),
                joinedload(OrderPortal.rolls).joinedload(Rolls.order_steps), 
        ).all())
    
    def get_order(self, id: int):
        return (
            self.db.query(OrderPortal).options(
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.flutes),
                joinedload(OrderPortal.american_box).joinedload(AmericanBox.order_steps),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.flutes),
                joinedload(OrderPortal.sheet_carton).joinedload(SheetCarton.order_steps),
                joinedload(OrderPortal.rolls).joinedload(Rolls.flutes),
                joinedload(OrderPortal.rolls).joinedload(Rolls.order_steps), 
        ).filter(OrderPortal.id == id).first())