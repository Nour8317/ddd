from datetime import datetime
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.production_line import ProductionLine
from domains.job_order.models.job_order import JobOrder
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.flut_roll_paper_associations import FlutRollPaperAssociations
from domains.job_order.repositories.production_line_repository import ProductionLineRepository
from domains.job_order.models.job_order_layers import JobOrderLayers
from domains.job_order.models.job_order_analytics import JobOrderAnalytics
from domains.items.models.order_steps import OrderStep

class ProductionLineService:
    def __init__(self, db):
        self.db = db
        self.repo = ProductionLineRepository(db)

    def get_last_production_line(self, job_order_id: int):
        return (
            self.db.query(ProductionLine)
            .filter(ProductionLine.job_order_id == job_order_id)
            .order_by(ProductionLine.created_at.desc())
            .first()
        )
        
    def _check_and_complete_job_order(self, job_order_id: int):
        all_american_boxes = (
            self.db.query(JobOrderAmericanBox)
            .filter(JobOrderAmericanBox.job_order_id == job_order_id)
            .all()
        )
        all_sheet_cartons = (
            self.db.query(JobOrderSheetCarton)
            .filter(JobOrderSheetCarton.job_order_id == job_order_id)
            .all()
        )
        all_rolls = (
            self.db.query(JobOrderRolls)
            .filter(JobOrderRolls.job_order_id == job_order_id)
            .all()
        )
        
        all_items = all_american_boxes + all_sheet_cartons + all_rolls
        
        if not all_items:
            return
        
        all_items_ready = all(item.status == "pending for qc" for item in all_items)
        
        if not all_items_ready:
            return

        job_order = (
            self.db.query(JobOrder)
            .filter(JobOrder.id == job_order_id)
            .first()
        )
        if job_order and job_order.status != "completed":
            job_order.status = "completed"
            job_order.ended_at = datetime.utcnow()
            self.db.add(job_order)
            self.db.commit()
            
    def add_production_step(
        self,
        job_order_id: int,
        step_id: int,
        quantity: int | None = None,
        sheet_weight: float | None = None,
        serial_number: str | None = None,
        length: float | None = None,
        width: float | None = None,
        actual_meter_length: float | None = None,
        status: str = "completed",
    ):
        now = datetime.utcnow()

        step = self.db.query(OrderStep).filter(OrderStep.id == step_id).first()
        if not step:
            raise HTTPException(status_code=404, detail="OrderStep not found")
        
        job_order = self.db.query(JobOrder).filter(JobOrder.id == job_order_id).first()
        if not job_order:
            raise HTTPException(status_code=404, detail="JobOrder not found")

        if job_order.status != "in progress":
            raise HTTPException(
                status_code=400,
                detail="JobOrder must be 'in progress' before adding production steps",
            )

        valid_item = None
        item = None
        item_filter = []
        item_type = None

        if step.american_box_id:
            item_type = "american_box"
            valid_item = (
                self.db.query(JobOrderAmericanBox)
                .filter(
                    JobOrderAmericanBox.job_order_id == job_order_id,
                    JobOrderAmericanBox.american_box_id == step.american_box_id,
                )
                .first()
            )
            item = valid_item.american_box if valid_item else None
            item_filter.append(OrderStep.american_box_id == step.american_box_id)

        elif step.sheet_carton_id:
            item_type = "sheet_carton"
            valid_item = (
                self.db.query(JobOrderSheetCarton)
                .filter(
                    JobOrderSheetCarton.job_order_id == job_order_id,
                    JobOrderSheetCarton.sheet_carton_id == step.sheet_carton_id,
                )
                .first()
            )
            item = valid_item.sheet_carton if valid_item else None
            item_filter.append(OrderStep.sheet_carton_id == step.sheet_carton_id)

        elif step.roll_id:
            item_type = "roll"
            valid_item = (
                self.db.query(JobOrderRolls)
                .filter(
                    JobOrderRolls.job_order_id == job_order_id,
                    JobOrderRolls.roll_id == step.roll_id,
                )
                .first()
            )
            item = valid_item.roll if valid_item else None
            item_filter.append(OrderStep.roll_id == step.roll_id)

        if not valid_item or not item:
            raise HTTPException(
                status_code=400,
                detail="This step does not belong to an item in this job order",
            )


        last_step_order = (
            self.db.query(func.max(OrderStep.step_order))
            .filter(*item_filter)
            .scalar()
        )

        existing = (
            self.db.query(ProductionLine)
            .filter(
                ProductionLine.job_order_id == job_order_id,
                ProductionLine.step_id == step_id,
            )
            .first()
        )

        if existing:
            raise HTTPException(status_code=400, detail="This step is already completed")

        prev_line = None
        if step.step_order > 1:
            prev_line = (
                self.db.query(ProductionLine)
                .join(OrderStep)
                .filter(
                    ProductionLine.job_order_id == job_order_id,
                    OrderStep.step_order == step.step_order - 1,
                    *item_filter,
                )
                .first()
            )

            if not prev_line:
                raise HTTPException(
                    status_code=400,
                    detail="Previous step must be completed for this item first",
                )

        production_weight = (
            (sheet_weight * quantity) / 1000
            if sheet_weight and quantity
            else 0
        )

        waste = 0
        if prev_line:
            prev_weight = prev_line.production_weight or 0
            if production_weight < prev_weight:
                waste = prev_weight - production_weight

        if actual_meter_length is None:
            if item_type != "roll":
                actual_meter_length = (
                    (quantity * item.sheet_length)
                    / valid_item.number_of_outs
                    / 100
                    if quantity
                    and valid_item.number_of_outs
                    and getattr(item, "sheet_length", None)
                    else 0
                )

        length = length if length is not None else 0
        width = width if width is not None else 0

        new_line = ProductionLine(
            job_order_id=job_order_id,
            step_id=step_id,
            status=status,
            quantity=quantity,
            sheet_weight=sheet_weight,
            production_weight=production_weight,
            actual_meter_length=actual_meter_length,
            length=length,
            width=width,
            waste=waste,
            created_at=now,
        )
        self.db.add(new_line)  
        job_order.total_waste_weight += waste

        if step.step_order == last_step_order:
            job_order.total_produced_weight = (
                (job_order.total_produced_weight or 0) + production_weight
            )
            valid_item.status = "pending for qc"
            self.db.add(valid_item)
            self.db.flush()
            self.db.commit()
            self._check_and_complete_job_order(job_order_id)

        self.db.add(job_order)
        if valid_item:
            valid_item.produced_weight = (valid_item.produced_weight or 0) + production_weight
            valid_item.total_waste = (valid_item.total_waste or 0) + waste
            self.db.add(valid_item)
        self.db.commit()
        # self.db.flush()
        try:
            if step.step_order == 1:
                analytics_exists = (
                    self.db.query(JobOrderAnalytics)
                    .filter(JobOrderAnalytics.job_order_id == job_order_id)
                    .first()
                )

                if not analytics_exists:
                    total_items = (
                        len(job_order.sheet_cartons)
                        + len(job_order.american_boxes)
                        + len(job_order.rolls)
                    )
                    job_order_layers = self.db.query(JobOrderLayers).filter(JobOrderLayers.job_order_id == job_order_id).all()
                    layers_weight = sum(layer.calculated_weight or 0 for layer in job_order_layers)
                    rolls_waste_weight = (
                        self.db.query(func.coalesce(func.sum(FlutRollPaperAssociations.waste_weight), 0))
                        .filter(FlutRollPaperAssociations.job_order_id == job_order_id)
                        .scalar()
                    )

                    used_weight = layers_weight + rolls_waste_weight
                    

                    completed_step1 = (
                        self.db.query(ProductionLine)
                        .join(OrderStep)
                        .filter(
                            ProductionLine.job_order_id == job_order_id,
                            OrderStep.step_order == 1,
                        )
                        .count()
                    )

                    if completed_step1 == total_items:
                        total_production_weight = (
                            self.db.query(func.sum(ProductionLine.production_weight))
                            .join(OrderStep)
                            .filter(
                                ProductionLine.job_order_id == job_order_id,
                                OrderStep.step_order == 1,
                            )
                            .scalar()
                            or 0
                        )

                        total_meter_length = (
                            self.db.query(func.sum(ProductionLine.actual_meter_length))
                            .join(OrderStep)
                            .filter(
                                ProductionLine.job_order_id == job_order_id,
                                OrderStep.step_order == 1,
                            )
                            .scalar()
                            or 0
                        )
                        if job_order.order_type == "double":
                            total_meter_length = total_meter_length / 2
                            
                        total_trim_waste = 0

                        roll_assocs = (
                            self.db.query(FlutRollPaperAssociations)
                            .filter(FlutRollPaperAssociations.job_order_id == job_order_id)
                            .all()
                        )

                        for assoc in roll_assocs:
                            paper_roll = assoc.paper_roll
                            if not paper_roll:
                                continue

                            assoc.trim_cm = abs(
                                paper_roll.roll_width - job_order.working_width
                            )

                            assoc.trim_waste = (
                                assoc.trim_cm
                                * paper_roll.gsm
                                * total_meter_length
                            ) / 100000 if assoc.trim_cm > 0 else 0

                            total_trim_waste += assoc.trim_waste or 0

                        total_waste = abs(total_production_weight - used_weight)
                        actual_waste = total_waste - total_trim_waste

                        analytics = JobOrderAnalytics(
                            job_order_id=job_order_id,
                            total_production_weight=total_production_weight,
                            total_waste=total_waste,
                            trim_waste=total_trim_waste,
                            actual_waste=actual_waste,
                            actual_meter_length=total_meter_length,
                        )
                        job_order.total_waste_weight += actual_waste
                        job_order.total_trim_waste += total_trim_waste
                        self.db.add(job_order)
                        self.db.add(analytics)

            self.db.commit()
            return new_line

        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=400,
                detail="Failed to create production step",
            )
