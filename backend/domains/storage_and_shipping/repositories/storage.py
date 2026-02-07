from typing import Optional
from sqlalchemy.orm import Session, joinedload
from domains.storage_and_shipping.models.storage import Storage
from domains.storage_and_shipping.models.storage_batch import StorageBatch
from shared.base import BaseRepository

class StorageRepository(BaseRepository[Storage]):
    def __init__(self, db: Session):
        super().__init__(Storage, db)

    def get_all_with_details(
        self,
        job_order_american_box_id: Optional[int] = None,
        job_order_sheet_carton_id: Optional[int] = None,
        job_order_rolls_id: Optional[int] = None,
    ) -> list[Storage]:

        query = self.db.query(Storage).options(
            joinedload(Storage.job_order_american_box).joinedload("american_box"),
            joinedload(Storage.job_order_rolls).joinedload("roll"),
            joinedload(Storage.job_order_sheet_carton).joinedload("sheet_carton"),
            joinedload(Storage.job_order_american_box).joinedload("job_order"),
            joinedload(Storage.job_order_rolls).joinedload("job_order"),
            joinedload(Storage.job_order_sheet_carton).joinedload("job_order"),
        )

        if job_order_american_box_id:
            query = query.filter(Storage.job_order_american_box_id == job_order_american_box_id)
        if job_order_sheet_carton_id:
            query = query.filter(Storage.job_order_sheet_carton_id == job_order_sheet_carton_id)
        if job_order_rolls_id:
            query = query.filter(Storage.job_order_rolls_id == job_order_rolls_id)

        return query.all()
    
    def get_storage_batches(self):
        storage = self.db.query(StorageBatch).options(
            joinedload(StorageBatch.storage)
            )
        return storage.all()
    
    def get_batch_by_batch_serial(self, serial:str):
        batch = self.db.query(StorageBatch).filter(
            StorageBatch.batch_serial == serial
        ).first()
        return batch