from fastapi import HTTPException
from sqlalchemy.orm import Session
from domains.admin.repositories.order_portal_repository import OrderPortalRepository
from domains.admin.schemas.order_portal import OrderPortalCreate, OrderPortalUpdate

class OrderPortalService:
    def __init__(self, db: Session):
        self.repo = OrderPortalRepository(db)

    def get_all_orders(self):
        orders = self.repo.get_all_orders()
        if not orders:
            raise HTTPException(status_code=400, detail="failed to fetch orders")
        return orders

    def get_order(self, id: int):
        order = self.repo.get_order(id)
        if not order:
            raise ValueError("Order not found")
        return order

    def get_pending_orders(self):
        orders = self.repo.get_pending_orders()
        if not orders:
            raise HTTPException(status_code=400, detail="failed to fetch pending orders")
        return orders
    
    def get_in_progress_orders(self):
        orders = self.repo.get_in_progress_orders()
        if not orders:
            raise HTTPException(status_code=400, detail="failed to fetch in progress orders")
        return orders
    
    def get_ordered_orders(self):
        orders = self.repo.get_ordered_orders()
        if not orders:
            raise HTTPException(status_code= 400, detail="no Ordered Orderes found!")
        return orders
    
    def create_order(self, data: OrderPortalCreate):
        return self.repo.create(data.dict())

    def update_order(self, id: int, data: OrderPortalUpdate):
        updated = self.repo.update(id, data.dict(exclude_unset=True))
        if not updated:
            raise ValueError("Order not found")
        return updated

    def delete_order(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise ValueError("Order not found")
        return {"message": "Order deleted successfully"}
