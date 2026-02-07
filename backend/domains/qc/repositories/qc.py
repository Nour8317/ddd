from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from domains.qc.models.qc import QC
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_rolls import JobOrderRolls
from shared.base import BaseRepository


class QCRepository(BaseRepository[QC]):
    def __init__(self, db: Session):
        super().__init__(QC, db)

    def get_with_related(self, id: int) -> Optional[QC]:
        qc = self.db.query(QC).filter(QC.id == id).first()
        if not qc:
            return None

        if qc.american_box_job_order_id:
            qc.job_order_american_box = (
                self.db.query(JobOrderAmericanBox)
                .options(joinedload(JobOrderAmericanBox.american_box))
                .filter(JobOrderAmericanBox.id == qc.american_box_job_order_id)
                .first()
            )
            qc.item = qc.job_order_american_box.american_box if qc.job_order_american_box else None

        elif qc.sheet_carton_job_order_id:
            qc.job_order_sheet_carton = (
                self.db.query(JobOrderSheetCarton)
                .options(joinedload(JobOrderSheetCarton.sheet_carton))
                .filter(JobOrderSheetCarton.id == qc.sheet_carton_job_order_id)
                .first()
            )
            qc.item = qc.job_order_sheet_carton.sheet_carton if qc.job_order_sheet_carton else None

        elif qc.rolls_job_order_id:
            qc.job_order_rolls = (
                self.db.query(JobOrderRolls)
                .options(joinedload(JobOrderRolls.rolls))
                .filter(JobOrderRolls.id == qc.rolls_job_order_id)
                .first()
            )
            qc.item = qc.job_order_rolls.rolls if qc.job_order_rolls else None

        if qc.job_order_id:
            qc.job_order = qc.job_order or qc.job_order_american_box.job_order or qc.job_order_sheet_carton.job_order or qc.job_order_rolls.job_order

        return qc

    def get_all_with_related(self) -> List[QC]:
        return (
        self.db.query(QC)
        .options(
            joinedload(QC.job_order).joinedload("items"),  # Ensure `items` is loaded
            joinedload(QC.job_order_american_box).joinedload("item_id"),  # Ensure `item_id` is loaded
            joinedload(QC.job_order_sheet_carton),
            joinedload(QC.job_order_rolls),
        )
        .all()
    )
