from sqlalchemy.orm import Session
from shared.base import BaseRepository
from domains.admin.models.paper_type import PaperType

class PaperTypeRepository(BaseRepository):
    def __init__(self, db: Session):
        super().__init__(PaperType, db)