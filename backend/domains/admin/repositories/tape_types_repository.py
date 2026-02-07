from shared.base import BaseRepository
from sqlalchemy.orm import Session
from domains.admin.models.tape_types import TapeTypes
from fastapi import HTTPException


class TapeTypesRepository(BaseRepository[TapeTypes]):
    def __init__(self, db: Session):
        super().__init__(TapeTypes, db)

    def create(self, data: dict):

        tape_type = (
            self.db.query(TapeTypes)
            .filter(
                TapeTypes.code == data.get("code"),
                TapeTypes.type_name == data.get("type_name")
            )
            .first()
        )

        if tape_type:
            raise HTTPException(
                status_code=400,
                detail="This tape type already exists"
            )

        tape_type = TapeTypes(**data)

        self.db.add(tape_type)
        self.db.commit()
        self.db.refresh(tape_type)

        return tape_type
