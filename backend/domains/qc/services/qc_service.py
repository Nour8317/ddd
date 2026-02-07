from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List
from domains.admin.models.order_portal import OrderPortal
from domains.qc.models.qc import QC
from domains.qc.repositories.qc import QCRepository
from domains.qc.schemas.qc import QCCreate, QCUpdate, QCResponse
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton

class QCService:
    def __init__(self, db: Session):
        self.repo = QCRepository(db)

    def get_all(self) -> List[QC]:
        return self.repo.get_all()

    def get_by_id(self, id: int) -> QC:
        qc = self.repo.get(id)
        if not qc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QC not found")
        return qc
    def create(self, qc_data: QCCreate) -> QC:
        data = qc_data.dict(exclude_unset=True)

        if data.get("american_box_job_order_id"):
            job_order = self.repo.db.query(JobOrderAmericanBox).filter(
                JobOrderAmericanBox.id == data["american_box_job_order_id"]
            ).first()
            if not job_order:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="American Box job order not found")

            job_order.status = "pending for storage"
            self.repo.db.commit()
            self.repo.db.refresh(job_order)


            self.repo.db.query(OrderPortal).filter(
                OrderPortal.job_order_id == job_order.job_order_id,
                OrderPortal.american_box_id == job_order.american_box_id
            ).update({"status": "pending for storage"}, synchronize_session=False)
            self.repo.db.commit()

            data["item_id"] = job_order.american_box_id
            data["job_order_id"] = job_order.job_order_id

        elif data.get("sheet_carton_job_order_id"):
            job_order = self.repo.db.query(JobOrderSheetCarton).filter(
                JobOrderSheetCarton.id == data["sheet_carton_job_order_id"]
            ).first()
            if not job_order:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sheet Carton job order not found")

            job_order.status = "pending for storage"
            self.repo.db.commit()
            self.repo.db.refresh(job_order)

            self.repo.db.query(OrderPortal).filter(
                OrderPortal.job_order_id == job_order.job_order_id,
                OrderPortal.sheet_carton_id == job_order.sheet_carton_id
            ).update({"status": "pending for storage"}, synchronize_session=False)
            self.repo.db.commit()

            data["item_id"] = job_order.sheet_carton_id
            data["job_order_id"] = job_order.job_order_id

        elif data.get("rolls_job_order_id"):
            job_order = self.repo.db.query(JobOrderRolls).filter(
                JobOrderRolls.id == data["rolls_job_order_id"]
            ).first()
            if not job_order:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Rolls job order not found")

            job_order.status = "pending for storage"
            self.repo.db.commit()
            self.repo.db.refresh(job_order)

            self.repo.db.query(OrderPortal).filter(
                OrderPortal.job_order_id == job_order.job_order_id,
                OrderPortal.rolls_id == job_order.roll_id
            ).update({"status": "pending for storage"}, synchronize_session=False)
            self.repo.db.commit()

            data["item_id"] = job_order.roll_id
            data["job_order_id"] = job_order.job_order_id

        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="You must provide exactly one job order junction ID (american_box, sheet_carton, or rolls)."
            )

        return self.repo.create(data)

    # def create(self, qc_data: QCCreate) -> QC:
        # data = qc_data.dict(exclude_unset=True)

        # if data.get("american_box_job_order_id"):
        #     job_order = self.repo.db.query(JobOrderAmericanBox).filter(
        #         JobOrderAmericanBox.id == data["american_box_job_order_id"]
        #     ).first()
        #     if not job_order:
        #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="American Box job order not found")
            
        #     job_order.status = "pending for storage"
        #     self.repo.db.commit()
            
        #     self.repo.db.refresh(job_order)
        #     data["item_id"] = job_order.american_box_id
        #     data["job_order_id"] = job_order.job_order_id

        # elif data.get("sheet_carton_job_order_id"):
        #     job_order = self.repo.db.query(JobOrderSheetCarton).filter(
        #         JobOrderSheetCarton.id == data["sheet_carton_job_order_id"]
        #     ).first()
        #     if not job_order:
        #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sheet Carton job order not found")
            
        #     job_order.status = "pending for storage"
        #     self.repo.db.commit()
        #     self.repo.db.refresh(job_order)

        #     data["item_id"] = job_order.sheet_carton_id
        #     data["job_order_id"] = job_order.job_order_id

        # elif data.get("rolls_job_order_id"):
        #     job_order = self.repo.db.query(JobOrderRolls).filter(
        #         JobOrderRolls.id == data["rolls_job_order_id"]
        #     ).first()
        #     if not job_order:
        #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Rolls job order not found")
            
        #     job_order.status = "pending for storage"
        #     self.repo.db.commit()
        #     self.repo.db.refresh(job_order)

        #     data["item_id"] = job_order.roll_id
        #     data["job_order_id"] = job_order.job_order_id

        # else:
        #     raise HTTPException(
        #         status_code=status.HTTP_400_BAD_REQUEST,
        #         detail="You must provide exactly one job order junction ID (american_box, sheet_carton, or rolls)."
        #     )

        # return self.repo.create(data)
    
    def update(self, id: int, qc_data: QCUpdate) -> QC:
        updated = self.repo.update(id, qc_data.dict(exclude_unset=True))
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QC not found")
        return updated

    def delete(self, id: int) -> bool:
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="QC not found")
        return True
