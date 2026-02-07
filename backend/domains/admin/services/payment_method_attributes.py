from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from domains.admin.repositories.payment_method_attributes_repository import PaymentMethodAttributesRepository
from domains.admin.schemas.payment_method_attributes import (
    PaymentMethodAttributeCreate,
    PaymentMethodAttributeUpdate,
)

class PaymentMethodAttributesService:
    def __init__(self, db: Session):
        self.repo = PaymentMethodAttributesRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, id: int):
        attribute = self.repo.get(id)
        if not attribute:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment method attribute not found"
            )
        return attribute
    
    def get_by_payment_method_id(self, payment_method_id: int):
        return self.repo.get_by_payment_method_id(payment_method_id)
    
    def create(self, data: PaymentMethodAttributeCreate):
        return self.repo.create(data.dict())

    def update(self, id: int, data: PaymentMethodAttributeUpdate):
        updated = self.repo.update(id, data.dict(exclude_unset=True))
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment method attribute not found"
            )
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment method attribute not found"
            )
        return {"detail": "Payment method attribute deleted successfully"}
