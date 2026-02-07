from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from domains.job_order.models.production_line import ProductionLine
from shared.base import BaseRepository


class ProductionLineRepository(BaseRepository[ProductionLine]):
    def __init__(self, db: Session):
        super().__init__(ProductionLine, db)

    def get_by_job_order(self, job_order_id: int) -> List[ProductionLine]:
        return (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id == job_order_id)
            .all()
        )

    def get_pending_step(self, job_order_id: int) -> Optional[ProductionLine]:
        return (
            self.db.query(ProductionLine)
            .filter(
                and_(
                    ProductionLine.job_order_id == job_order_id,
                    ProductionLine.status == "pending",
                )
            )
            .order_by(ProductionLine.step_id.asc())
            .first()
        )

    def update_step_status(self, step_id: int, new_status: str) -> Optional[ProductionLine]:
        step = self.get(step_id)
        if not step:
            return None
        step.status = new_status
        self.db.commit()
        self.db.refresh(step)
        return step

    def add_step_entry(self, production_line: ProductionLine) -> ProductionLine:
        self.db.add(production_line)
        self.db.commit()
        self.db.refresh(production_line)
        return production_line
