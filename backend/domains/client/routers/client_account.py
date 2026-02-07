from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from core.database import get_db
from domains.client.schemas.client import ClientCreate, ClientOut, ClientWithOrdersResponse, ClientWithAccountingResponse
from domains.client.services.client_service import ClientService
from core.jwt_handler import get_current_admin, check_any_resource_permission
from domains.customer.services.currency_account_service import CurrencyAccountService
from domains.customer.schemas.currency_account import CurrencyAccountOut

router = APIRouter()

@router.post("/", response_model=ClientOut, dependencies=[Depends(check_any_resource_permission(["client account"]))])
def create_client(client: ClientCreate, db: Session = Depends(get_db)):
    return ClientService(db).create_client(client)

@router.get("/", response_model=List[ClientOut])
def get_all_clients(db: Session = Depends(get_db)):
    return ClientService(db).get_all_clients()


@router.get("/without-accounting", response_model=List[ClientOut])
def get_clients_without_accounting(db: Session = Depends(get_db)):
    return ClientService(db).get_clients_without_accounting()


@router.get("/{client_id}", response_model=ClientOut)
def get_client(client_id: int, db: Session = Depends(get_db)):
    return ClientService(db).get_client(client_id)

@router.get("/currency-accounts/by-client/{client_id}", response_model=list[CurrencyAccountOut])
def get_currency_accounts_by_client(client_id: int, db: Session = Depends(get_db)):
    service = CurrencyAccountService(db)
    return service.get_by_client_id(client_id)


@router.get("/client/{client_id}", response_model=ClientWithOrdersResponse)
def get_client_with_orders(client_id: int, db: Session = Depends(get_db)):
    return ClientService(db).get_client_with_orders(client_id)

@router.get("/{client_id}/accounting", response_model=ClientWithAccountingResponse)
def get_client_with_accounting(
    client_id: int,
    db: Session = Depends(get_db),
):
    return ClientService(db).get_client_with_accounting(client_id)

@router.get("/clients/summary")
def get_clients_summary(db: Session = Depends(get_db)):
    return ClientService(db).get_summary()

@router.put("/{client_id}", response_model=ClientOut, dependencies=[Depends(get_current_admin)])
def update_client(client_id: int, update: ClientCreate, db: Session = Depends(get_db)):
    return ClientService(db).update_client(client_id, update)

@router.delete("/{client_id}", response_model=ClientOut, dependencies=[Depends(get_current_admin)])
def delete_client(client_id: int, db: Session = Depends(get_db)):
    return ClientService(db).delete_client(client_id)

