from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.schemas.job_order_items_schema import JobOrderAmericanBoxDetailsOut, JobOrderRollsDetailsOut, JobOrderSheetCartonDetailsOut

class JobOrderItemsRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):

        american_boxes = (
            self.db.query(JobOrderAmericanBox)
            .options(
                selectinload(JobOrderAmericanBox.american_box),
                selectinload(JobOrderAmericanBox.storage)  
            )
            .all()
        )


        rolls = (
            self.db.query(JobOrderRolls)
            .options(
                selectinload(JobOrderRolls.roll),
                selectinload(JobOrderRolls.storage) 
            )
            .all()
        )

        sheet_cartons = (
            self.db.query(JobOrderSheetCarton)
            .options(
                selectinload(JobOrderSheetCarton.sheet_carton),
                selectinload(JobOrderSheetCarton.storage) 
            )
            .all()
        )

        return american_boxes, sheet_cartons, rolls
        

    def get_by_serial_number(self, serial_number: str):
        if serial_number.startswith("ORD-1-"):
            item = (
                self.db.query(JobOrderAmericanBox)
                .filter(JobOrderAmericanBox.serial_number == serial_number)
                # .options(selectinload(JobOrderAmericanBox.american_box))
                .first()
            )
            if not item:
                raise HTTPException(status_code=404, detail="American box not found")
            return JobOrderAmericanBoxDetailsOut.from_orm(item)

        elif serial_number.startswith("ORD-2-"):
            item = (
                self.db.query(JobOrderSheetCarton)
                .filter(JobOrderSheetCarton.serial_number == serial_number)
                # .options(selectinload(JobOrderSheetCarton.sheet_carton))
                .first()
            )
            if not item:
                raise HTTPException(status_code=404, detail="Sheet carton not found")
            return JobOrderSheetCartonDetailsOut.from_orm(item)

        elif serial_number.startswith("ORD-3-"):
            item = (
                self.db.query(JobOrderRolls)
                .filter(JobOrderRolls.serial_number == serial_number)
                # .options(selectinload(JobOrderRolls.roll))
                .first()
            )
            if not item:
                raise HTTPException(status_code=404, detail="Roll not found")
            return JobOrderRollsDetailsOut.from_orm(item)

        else:
            raise HTTPException(status_code=400, detail="Invalid serial number")