from sqlalchemy.orm import Session
from domains.admin.models.forms import Form 
from shared.base import BaseRepository

class FormRepository(BaseRepository[Form]):
    def __init__ (self, db: Session):
        super().__init__(Form, db)