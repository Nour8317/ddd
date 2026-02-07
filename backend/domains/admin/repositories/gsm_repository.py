from shared.base import BaseRepository
from domains.admin.models.gsm import Gsm

class GsmRepository(BaseRepository[Gsm]):
    def __init__(self,db):
        super().__init__(Gsm,db)
