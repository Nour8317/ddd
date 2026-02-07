
from sqlalchemy.orm import Session
from domains.job_order.repositories.job_order_steps_repository import JobOrderStepsRepository
from domains.job_order.schemas.job_order_steps import JobOrderStepCreate, JobOrderStepUpdate

class JobOrderStepsService:
    def __init__(self, db: Session):
        self.repo = JobOrderStepsRepository(db)

    def create_step(self, step_data: JobOrderStepCreate):
        return self.repo.create(step_data.dict())

    def get_step(self, step_id: int):
        return self.repo.get(step_id)

    def get_all_steps(self):
        return self.repo.get_all()

    def update_step(self, step_id: int, step_data: JobOrderStepUpdate):
        return self.repo.update(step_id, step_data.dict(exclude_unset=True))

    def delete_step(self, step_id: int):
        return self.repo.delete(step_id)
