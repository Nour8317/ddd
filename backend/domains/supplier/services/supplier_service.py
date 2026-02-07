from fastapi import HTTPException
from psycopg2 import IntegrityError
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.supplier_repository import SupplierRepository
from domains.supplier.schemas.supplier import SupplierCreate, SupplierUpdate
from domains.supplier.models.supplier import Supplier

class SupplierService:
    def __init__(self, db: Session):
        self.repo = SupplierRepository(db)

    def get(self, id: int) -> Optional[Supplier]:
        return self.repo.get(id)

    def get_all(self) -> List[Supplier]:
        return self.repo.get_all()

    def create(self, obj_in: SupplierCreate) -> Supplier:
        existing_supplier = self.repo.get_by_name_and_type(obj_in.supplier_name, obj_in.type)
        if existing_supplier:
            raise HTTPException(status_code=400, detail="Supplier with the same name and type already exists")

        try:
            supp = self.repo.create(obj_in.dict())
            updated = self.repo.update(supp.id, {"code": f"Supp-{supp.id:04d}"})
            return updated
        except IntegrityError:
            raise HTTPException(status_code=400, detail="Supplier with the same name and type already exists")


    def update(self, id: int, obj_in: SupplierUpdate | dict) -> Optional[Supplier]:
        if isinstance(obj_in, dict):
            return self.repo.update(id, obj_in)
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def get_by_code(self, code: str) -> Optional[Supplier]:
        return self.repo.get_by_code(code)
    
    def get_paper_roll_supplier(self):
        return self.repo.get_paper_roll_supplier()
    
    def get_component_supplier(self):
        return self.repo.get_component_supplier()


    def get_tapes_supplier(self):
        return self.repo.get_tapes_supplier()

    def get_last_supplier(self):
        return self.repo.get_last_supplier()

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
