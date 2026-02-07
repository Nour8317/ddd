from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from typing import List, Optional
from domains.inventory.models.raw_materials import RawMaterial
from domains.inventory.models.paper_roll import PaperRoll
from shared.base import BaseRepository
from domains.supplier.models.purchase_order import PurchaseOrder
from domains.inventory.schemas.paper_roll import PaperRollOut


class PaperRollRepository(BaseRepository[PaperRoll]):
    def __init__(self, db: Session):
        super().__init__(PaperRoll,db)

    def get_by_raw_material(self, raw_material_id: int) -> List[PaperRoll]:
        return (
            self.db.query(PaperRoll)
            .filter(PaperRoll.raw_id == raw_material_id, PaperRoll.status == "available")
            .all()
        )
    def get_need_to_be_returned(self):
        return(
            self.db.query(PaperRoll)
            .filter(PaperRoll.status == "need to be returned")
            .all()
        )

    def get_groups(self):
        return (
            self.db.query(
                PaperRoll.gsm,
                RawMaterial.category,
                RawMaterial.degree,
                PaperRoll.paper_type,
                PaperRoll.raw_id,
                func.count(PaperRoll.id).label("count"),
            )
            .join(RawMaterial, PaperRoll.raw_id == RawMaterial.id)
            .group_by(
                PaperRoll.gsm,
                RawMaterial.category,
                RawMaterial.degree,
                PaperRoll.paper_type,
                PaperRoll.raw_id,
            )
            .having(func.count(PaperRoll.id) > 1)
            .all()
        )
    def get_by_serial(self, serial_number: str) -> Optional[PaperRoll]:
        return (
            self.db.query(PaperRoll)
            .options(
                joinedload(PaperRoll.purchase_order)
                .joinedload(PurchaseOrder.supplier)
            )
            .filter(PaperRoll.serial_number == serial_number)
            .first()
        )
        
    def get_by_id(self, id: int) -> Optional[PaperRoll]:
        return self.db.query(PaperRoll).filter(PaperRoll.id == id).first()
    
    def get_all_with_supplier(self)-> List[PaperRoll]:
        rolls = self.get_all()
        return [
            PaperRollOut.model_validate(
                {
                    **roll.__dict__,
                    "supplier": roll.purchase_order.supplier
                    if roll.purchase_order
                    else None,
                }
            )
            for roll in rolls
        ]

    
