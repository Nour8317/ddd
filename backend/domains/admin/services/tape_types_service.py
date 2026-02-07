from sqlalchemy.orm import Session
from typing import List
from domains.admin.schemas.tape_types import TapeTypesCreate
from domains.admin.repositories.tape_types_repository import TapeTypesRepository
from domains.admin.models.tape_types import TapeTypes

class TapeTypesService:
    def __init__(self, db: Session):
        self.repo = TapeTypesRepository(db)

    def get(self, id: int):
        return self.repo.get(id)

    def get_all(self) -> List[TapeTypes]:
        return self.repo.get_all()

    def create(self, obj_in: TapeTypesCreate):
        return self.repo.create(obj_in.dict())

    def update(self, id: int, obj_in: TapeTypesCreate):
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def delete(self, id: int):
        return self.repo.delete(id)
