from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from domains.admin.repositories.payment_methods_repository import PaymentMethodsRepository
from domains.admin.schemas.payment_methods import (
    PaymentMethodCreate,
    PaymentMethodUpdate,
)

class PaymentMethodsService:
    def __init__(self, db: Session):
        self.repo = PaymentMethodsRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, id: int):
        method = self.repo.get(id)
        if not method:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment method not found")
        return method

    def create(self, data: PaymentMethodCreate):
        return self.repo.create(data.dict())

    def update(self, id: int, data: PaymentMethodUpdate):
        updated = self.repo.update(id, data.dict(exclude_unset=True))
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment method not found")
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment method not found")
        return {"detail": "Payment method deleted successfully"}
