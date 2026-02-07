from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from domains.customer.schemas.accounting import AccountingResponse
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.items.schemas.rolls import RollsOut
from domains.customer.schemas.currency_account import CurrencyAccountResponse

class ClientBase(BaseModel):
    name: str
    email: str
    contact: str

class ClientCreate(ClientBase):
    pass


class ClientWithOrdersResponse(BaseModel):
    id: int
    name: str
    email: str
    contact: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    american_boxes: List[AmericanBoxOut] = []
    sheet_cartons: List[SheetCartonOut] = []
    rolls: List[RollsOut] = []

class ClientOut(ClientBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    model_config = {
        "from_attributes": True
    }

class ClientWithAccountingResponse(BaseModel):
    id: int
    name: str
    email: str
    contact: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    accountings: List[AccountingResponse] = []
    currency_accounts: List[CurrencyAccountResponse] = []