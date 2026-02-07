from sqlalchemy.orm import Session
from typing import List, Optional
from domains.inventory.models.raw_materials_summary import RawMaterialsSummary
from domains.supplier.models.supplier import Supplier
from shared.base import BaseRepository

class RawMaterialsSummaryRepository(BaseRepository[RawMaterialsSummary]):
    def __init__(self, db: Session):
        super().__init__(RawMaterialsSummary, db)
    
    def get_all_with_supplier(self) -> List[tuple]:
        """Returns list of (RawMaterialsSummary, Supplier) tuples"""
        return (
            self.db.query(RawMaterialsSummary, Supplier)
            .outerjoin(Supplier, RawMaterialsSummary.supp_id == Supplier.id)
            .all()
        )
    
    def get_by_id_with_supplier(self, id: int) -> Optional[tuple]:
        """Returns (RawMaterialsSummary, Supplier) tuple or None"""
        return (
            self.db.query(RawMaterialsSummary, Supplier)
            .outerjoin(Supplier, RawMaterialsSummary.supp_id == Supplier.id)
            .filter(RawMaterialsSummary.id == id)
            .first()
        )
