from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from domains.customer.models.accounting import Accounting
from domains.customer.repositories.accounting_repository import AccountingRepository

class AccountingService:
    def __init__(self, db:Session):
        self.repo = AccountingRepository(db)

    def get_all(self):
        return self.repo.get_all_with_client()
    
    def get_by_id(self,id:int):
        account = self.repo.get_by_id_with_client(id)
        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Account with id = {id} not found",
            )
        return account
    

    def get_by_client_account_id(self, client_account_id:int):
        account = self.repo.get_by_client_account_id(client_account_id)
        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Account with client_account_id = {client_account_id} not found",
            )
        return account
    
    def create(self, data:dict, created_by:int):
        existing_accounting = self.repo.db.query(Accounting).filter(Accounting.client_account_id == data['client_account_id']).first()
        if existing_accounting:
            raise HTTPException(status_code=400, detail="This client already has an accounting record.")

        db_obj = Accounting(**data)
        db_obj.created_by = created_by
        self.repo.db.add(db_obj)
        self.repo.db.commit()
        self.repo.db.refresh(db_obj)
        return db_obj
    

    def update(self, id: int, data: dict, updated_by: int):
        account = self.repo.get(id)
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="account not found")

        for key, value in data.items():
            setattr(account, key, value)

        account.updated_by = updated_by
        self.repo.db.commit()
        self.repo.db.refresh(account)
        return account

    def delete(self, id: int):
        success = self.repo.delete(id)
        if not success:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="account not found")
        return {"detail": "account deleted successfully"}