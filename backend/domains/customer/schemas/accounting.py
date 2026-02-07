from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from domains.customer.schemas.currency_account import CurrencyAccountResponse
# from .currency_account import CurrencyAccountResponse



class ClientBase(BaseModel):
    name: str
    email: str
    contact: str

class ClientOut(ClientBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    model_config = {
        "from_attributes": True
    }

class AccountingBase(BaseModel):
    client_account_id: int
    tax_code: Optional[str]
    billing_address: Optional[str]
    shipping_address: Optional[str]
    contact_person: Optional[str]
    additional_attributes: Optional[List[dict]]

class AccountingCreate(AccountingBase):
    pass
class AccountingUpdate(AccountingBase):
    pass

class AccountingResponse(AccountingBase):
    id: int
    client: Optional[ClientOut] = None  
    contact_person: Optional[str] = None
    created_by: Optional[int]
    created_at: Optional[datetime]
    updated_by: Optional[int]
    updated_at: Optional[datetime]
    currency_accounts: List[CurrencyAccountResponse] = []

    class Config:
        from_attributes = True
