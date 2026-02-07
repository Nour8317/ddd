from fastapi import HTTPException
from sqlalchemy.orm import Session
from domains.inventory.repositories.adhesives_glue_repository import AdhesivesGlueRepository
from domains.inventory.schemas.adhesives_glue import AdhesivesGlueCreate
from domains.inventory.models.adhesives_glue import AdhesivesGlue
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount


class AdhesivesGlueService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = AdhesivesGlueRepository(db)

    def create(self, data: AdhesivesGlueCreate) -> AdhesivesGlue:
        account = self.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == data.supplier_currency_account_id
        ).first()

        if not account:
            raise HTTPException(status_code=404, detail="Supplier currency account not found")

        glue_data = data.dict()
        glue_data["supplier_id"] = account.supplier_id 

        return self.repo.create_adhesive_glue(glue_data)

    def get_all(self) -> list[AdhesivesGlue]:
        return self.repo.get_all()

    def get_one(self, material_id: int) -> AdhesivesGlue:
        row = self.repo.get(material_id)
        if not row:
            raise HTTPException(status_code=404, detail="Glue material not found")
        return row

    def update(self, material_id: int, data: AdhesivesGlueCreate) -> AdhesivesGlue:
        row = self.repo.update(material_id, data.dict())
        if not row:
            raise HTTPException(status_code=404, detail="Glue material not found")
        return row

    def delete(self, material_id: int) -> dict:
        success = self.repo.delete(material_id)
        if not success:
            raise HTTPException(status_code=404, detail="Glue material not found")
        return {"detail": "Glue material deleted"}
    
    def deduct_quantity(self, material_id: int, quantity: float) -> AdhesivesGlue:
        glue_material = self.repo.get(material_id)
        if not glue_material:
            raise HTTPException(status_code=404, detail="Glue material not found")

        if glue_material.quantity < quantity:
            raise HTTPException(status_code=400, detail="Insufficient glue material quantity")

        glue_material.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(glue_material)
        return glue_material
