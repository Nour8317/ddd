from fastapi import HTTPException
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.admin.models.order_portal import OrderPortal
from domains.job_order.repositories.job_order_items import JobOrderItemsRepository
from domains.job_order.schemas.job_order_items_schema import JobOrderAmericanBoxDetailsOut, JobOrderItemsResponse, JobOrderRollsDetailsOut, JobOrderSheetCartonDetailsOut, StorageOut
from sqlalchemy.orm import Session
from domains.job_order.schemas.job_order_items_schema import (
    JobOrderAmericanBoxOut,
    JobOrderRollsOut,
    JobOrderSheetCartonOut
)
from sqlalchemy.orm import selectinload
from domains.job_order.models.production_line import ProductionLine


class JobOrderItemsService:
    def __init__(self, db: Session):
        self.repo = JobOrderItemsRepository(db)
        self.db = db


    def get_pending_for_qc_items(self) -> JobOrderItemsResponse:
        american_boxes, sheet_cartons, rolls = self.repo.get_all()

        if not american_boxes and not rolls and not sheet_cartons:
            raise HTTPException(status_code=404, detail="No items found for this job order")

        job_order_ids = {
            *(ab.job_order_id for ab in american_boxes),
            *(r.job_order_id for r in rolls),
            *(sc.job_order_id for sc in sheet_cartons),
        }

        production_lines = (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id.in_(job_order_ids))
            .all()
        )

        pl_map: dict[int, list] = {}
        for pl in production_lines:
            pl_map.setdefault(pl.job_order_id, []).append(pl)

        american_boxes_out = []
        for ab in american_boxes:
            storage_out = StorageOut.from_orm(ab.storage) if ab.storage else None

            ab_out = JobOrderAmericanBoxOut.from_orm(ab)
            ab_out.storage = storage_out
            ab_out.production_lines = pl_map.get(ab.job_order_id, [])

            american_boxes_out.append(ab_out)

        rolls_out = []
        for r in rolls:
            storage_out = StorageOut.from_orm(r.storage) if r.storage else None

            r_out = JobOrderRollsOut.from_orm(r)
            r_out.storage = storage_out
            r_out.production_lines = pl_map.get(r.job_order_id, [])

            rolls_out.append(r_out)

        sheet_cartons_out = []
        for sc in sheet_cartons:
            storage_out = StorageOut.from_orm(sc.storage) if sc.storage else None

            sc_out = JobOrderSheetCartonOut.from_orm(sc)
            sc_out.storage = storage_out
            sc_out.production_lines = pl_map.get(sc.job_order_id, [])

            sheet_cartons_out.append(sc_out)

        return JobOrderItemsResponse(
            american_boxes=american_boxes_out,
            rolls=rolls_out,
            sheet_cartons=sheet_cartons_out,
        )
            

    def get_american_box_detail(self, junction_id: int) -> JobOrderAmericanBoxDetailsOut:
        ab = (
            self.db.query(JobOrderAmericanBox)
            .options(
                selectinload(JobOrderAmericanBox.american_box),
                selectinload(JobOrderAmericanBox.job_order),
                selectinload(JobOrderAmericanBox.storage),
                selectinload(JobOrderAmericanBox.qc),
            )
            .filter(JobOrderAmericanBox.id == junction_id)
            .first()
        )

        if not ab:
            raise HTTPException(status_code=404, detail="American Box junction not found")

        production_lines = (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id == ab.job_order_id)
            .all()
        )

        order_portal = (
            self.db.query(OrderPortal)
            .filter(
                OrderPortal.job_order_id == ab.job_order_id,
                OrderPortal.american_box_id == ab.american_box_id,
            )
            .first()
        )

        setattr(ab, "client", getattr(order_portal, "client", None))
        setattr(ab, "production_lines", production_lines)

        return JobOrderAmericanBoxDetailsOut.from_orm(ab)

    def get_by_serial_number(self, serial_number: str):
        job_order_item = self.repo.get_by_serial_number(serial_number)
        if not job_order_item:
            raise HTTPException(status_code=404, detail="Job order item not found")
        if serial_number.startswith("ORD-1-"):
            return JobOrderAmericanBoxDetailsOut.from_orm(job_order_item)
        elif serial_number.startswith("ORD-2-"):
            return JobOrderRollsDetailsOut.from_orm(job_order_item)
        elif serial_number.startswith("ORD-3-"):
            return JobOrderSheetCartonDetailsOut.from_orm(job_order_item)

    def get_roll_detail(self, junction_id: int) -> JobOrderRollsDetailsOut:
        roll = (
            self.db.query(JobOrderRolls)
            .options(
                selectinload(JobOrderRolls.roll),
                selectinload(JobOrderRolls.job_order),
                selectinload(JobOrderRolls.storage),
                selectinload(JobOrderRolls.qc)
            )
            .filter(JobOrderRolls.id == junction_id)
            .first()
        )
        if not roll:
            raise HTTPException(status_code=404, detail="Roll junction not found")

        order_portal = (
            self.db.query(OrderPortal)
            .filter(
                OrderPortal.job_order_id == roll.job_order_id,
                OrderPortal.rolls_id == roll.roll_id
            )
            .first()
        )
        production_lines = (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id == roll.job_order_id)
            .all()
        )

        setattr(roll, "production_lines", production_lines)
        setattr(roll, "client", getattr(order_portal, "client", None))
        return JobOrderRollsDetailsOut.from_orm(roll)

    
    def get_sheet_carton_detail(self, junction_id: int) -> JobOrderSheetCartonDetailsOut:
        sc = (
            self.db.query(JobOrderSheetCarton)
            .options(
                selectinload(JobOrderSheetCarton.sheet_carton),
                selectinload(JobOrderSheetCarton.job_order),
                selectinload(JobOrderSheetCarton.storage),
                selectinload(JobOrderSheetCarton.qc)
            )
            .filter(JobOrderSheetCarton.id == junction_id)
            .first()
        )
        if not sc:
            raise HTTPException(status_code=404, detail="Sheet Carton junction not found")

        order_portal = (
            self.db.query(OrderPortal)
            .filter(
                OrderPortal.job_order_id == sc.job_order_id,
                OrderPortal.sheet_carton_id == sc.sheet_carton_id
            )
            .first()
        )
        production_lines = (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id == sc.job_order_id)
            .all()
        )

        setattr(sc, "production_lines", production_lines)


        setattr(sc, "client", getattr(order_portal, "client", None))
        return JobOrderSheetCartonDetailsOut.from_orm(sc)