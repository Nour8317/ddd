from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
from domains.inventory.schemas.stitching_material import StitchingMaterialCreate
from domains.inventory.models.stitching_material import StitchingMaterial
from domains.inventory.repositories.stitching_material_repository import StitchingMaterialRepository
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount


class StitchingMaterialService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = StitchingMaterialRepository(db)

    def create(self, data: StitchingMaterialCreate) -> StitchingMaterial:
        account = self.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == data.supplier_currency_account_id
        ).first()

        if not account:
            raise HTTPException(status_code=404, detail="Supplier currency account not found")

        row_data = data.dict()
        row_data["supplier_id"] = account.supplier_id 

        return self.repo.create(row_data)  


    def get_all(self) -> List[StitchingMaterial]:
        return self.repo.get_all()

    def get_by_id(self, id: int) -> StitchingMaterial:
        row = self.repo.get_by_id(id)
        if not row:
            raise HTTPException(status_code=404, detail="Material not found")
        return row

    def update(self, id: int, data: StitchingMaterialCreate) -> StitchingMaterial:
        row = self.repo.get_by_id(id)
        if not row:
            raise HTTPException(status_code=404, detail="Material not found")

        update_data = data.dict()

        if "supplier_currency_account_id" in update_data:
            account = self.db.query(SupplierCurrencyAccount).filter(
                SupplierCurrencyAccount.id == update_data["supplier_currency_account_id"]
            ).first()
            if not account:
                raise HTTPException(status_code=404, detail="Supplier currency account not found")
            update_data["supplier_id"] = account.supplier_id

        return self.repo.update(id, update_data) 


    def delete(self, id: int) -> dict:
        row = self.repo.get_by_id(id)
        if not row:
            raise HTTPException(status_code=404, detail="Material not found")
        self.repo.db.delete(row)
        self.repo.db.commit()
        return {"detail": "Material deleted successfully"}
    
    def create_stitching_material(self, obj):
        if not isinstance(obj, dict):
            obj = obj.dict()  
        return self.repo.create_stitching_material(obj)
    
    def deduct_quantity(self, material_id: int, quantity: int):
        material = self.repo.get_by_id(material_id)
        if not material:
            raise HTTPException(status_code=404, detail="Material not found")
        if material.quantity < quantity:
            raise HTTPException(status_code=400, detail="Insufficient material quantity")
        material.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(material)
        return material
