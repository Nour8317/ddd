from sqlalchemy.orm import Session
from shared.base import BaseRepository
from domains.job_order.models.job_order_steps import JobOrderStep

class JobOrderStepsRepository(BaseRepository[JobOrderStep]):
    def __init__ (self, db: Session):
        super().__init__(JobOrderStep, db)

    