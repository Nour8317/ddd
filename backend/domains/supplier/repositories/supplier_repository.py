from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from domains.supplier.models.supplier import Supplier
from shared.base import BaseRepository

class SupplierRepository(BaseRepository[Supplier]):
    def __init__(self, db: Session):
        super().__init__(Supplier, db)
    
    def get_all(self) -> List[Supplier]:
        return self.db.query(Supplier)\
            .options(joinedload(Supplier.supplier_currency_accounts))\
            .all()
    
    def get_paper_roll_supplier(self) -> List[Supplier]:
        return self.db.query(Supplier)\
            .filter(Supplier.type == "Paper Rolls")\
            .all()
    
    def get_component_supplier(self) -> List[Supplier]:
        return self.db.query(Supplier)\
            .filter(Supplier.type == "Components")\
            .all() 
    
    def get_tapes_supplier(self) -> List[Supplier]:
        return self.db.query(Supplier)\
            .filter(Supplier.type == "Tapes")\
            .all()
    
    def get(self, id: int) -> Optional[Supplier]:
        return self.db.query(Supplier)\
            .options(joinedload(Supplier.supplier_currency_accounts))\
            .filter(Supplier.id == id)\
            .first()
    
    def get_by_code(self, code: str) -> Optional[Supplier]:
        return self.db.query(Supplier)\
            .options(joinedload(Supplier.supplier_currency_accounts))\
            .filter(Supplier.code == code)\
            .first()
    
    def get_by_name_and_type(self, supplier_name: str, supplier_type: str) -> Optional[Supplier]:
        return self.db.query(Supplier)\
            .filter(Supplier.supplier_name == supplier_name, Supplier.type == supplier_type)\
            .first()

    def get_last_supplier(self):
        return self.db.query(Supplier)\
            .order_by(Supplier.id.desc())\
            .first()
