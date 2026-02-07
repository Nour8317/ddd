from sqlalchemy import func
from datetime import datetime,timezone
from collections import defaultdict
from typing import List
from sqlalchemy.orm import Session, selectinload,joinedload
from fastapi import HTTPException
from domains.items.models.american_box import AmericanBox
from domains.items.models.order_steps import OrderStep
from domains.items.models.flut import Flut
from domains.items.models.rolls import Rolls
from domains.items.models.sheet_carton import SheetCarton
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.schemas.order_steps import OrderStepResponse
from domains.items.schemas.rolls import RollsOut
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.admin.models.order_portal import OrderPortal
from domains.job_order.models.job_order import JobOrder
from domains.job_order.models.job_order_portal import JobOrderPortal
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_flut_rolls import JobOrderFlutRoll
from domains.job_order.models.flut_roll_paper_associations import FlutRollPaperAssociations
from domains.job_order.schemas.flut_roll_paper_associations import RollAssociationItem
from domains.job_order.schemas.job_order import FlutRollOut, JobOrderCreate, JobOrderItemOut, JobOrderOut, JobOrderResponse, RollJobOrderCreate
from domains.job_order.repositories.job_order_repository import JobOrderRepository
from domains.job_order.schemas.job_order_items import JobOrderAmericanBox
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_layers import JobOrderLayers
from domains.job_order.schemas.job_order_layer import JobOrderLayerOut
from domains.job_order.schemas.job_order_analytics import JobOrderAnalyticsOut
from domains.job_order.schemas.production_line import ProductionLineOut
from domains.inventory.models.paper_roll import PaperRoll
from domains.inventory.models.raw_materials_summary import RawMaterialsSummary  
from domains.client.schemas.client import ClientOut
from domains.supplier.models.supplier import Supplier

class JobOrderService:
    def __init__(self, db: Session):
        self.repo = JobOrderRepository(db)
        self.db = db

    def create_job_order(self, data: JobOrderCreate):
        polygon_types = set()
        polygon_categories = set()
        all_flutes_by_layer = {}
        order_portals = self.db.query(OrderPortal).filter(OrderPortal.id.in_(data.order_portal_ids)).all()
        if len(order_portals) != len(data.order_portal_ids):
            found_ids = {p.id for p in order_portals}
            missing_ids = [oid for oid in data.order_portal_ids if oid not in found_ids]
            raise HTTPException(
                status_code=404, 
                detail=f"Some Order Portals not found: IDs {missing_ids}"
            )

        self.db.commit()
        for item in data.items:
            if item.item_type == "american_box":
                box = self.db.query(AmericanBox).filter(AmericanBox.id == item.item_id).first()
                if not box:
                    raise HTTPException(status_code=404, detail="AmericanBox not found")
                polygon_types.add(box.polygon_type)
                polygon_categories.add(box.polygon_category)
                flutes = self.db.query(Flut).filter(Flut.american_box_id == box.id).order_by(Flut.layer_number).all()
            elif item.item_type == "sheet_carton":
                sheet = self.db.query(SheetCarton).filter(SheetCarton.id == item.item_id).first()
                if not sheet:
                    raise HTTPException(status_code=404, detail="SheetCarton not found")
                polygon_types.add(sheet.polygon_type)
                polygon_categories.add(sheet.polygon_category)
                flutes = self.db.query(Flut).filter(Flut.sheet_carton_id == sheet.id).order_by(Flut.layer_number).all()
            elif item.item_type == "rolls":
                roll = self.db.query(Rolls).filter(Rolls.id == item.item_id).first()
                if not roll:
                    raise HTTPException(status_code=404, detail="Roll not found")
                flutes = self.db.query(Flut).filter(Flut.roll_id == roll.id).order_by(Flut.layer_number).all()
            else:
                continue

            for idx, flute in enumerate(flutes):
                if idx not in all_flutes_by_layer:
                    all_flutes_by_layer[idx] = []
                all_flutes_by_layer[idx].append((flute.id, flute.layer_number, flute.weight))

        if len(polygon_types) > 1 or len(polygon_categories) > 1:
            raise HTTPException(status_code=400, detail="All items must have the same polygon_type and polygon_category.")

        order_working_width = 0
        for item in data.items:
            if item.item_type == "american_box":
                sheet_width = self.db.query(AmericanBox).filter(AmericanBox.id == item.item_id).first().sheet_width
            elif item.item_type == "sheet_carton":
                sheet_width = self.db.query(SheetCarton).filter(SheetCarton.id == item.item_id).first().sheet_width
            elif item.item_type == "rolls":
                sheet_width = self.db.query(Rolls).filter(Rolls.id == item.item_id).first().roll_width
            else:
                continue

            if item.number_of_outs is None or sheet_width is None:
                raise HTTPException(status_code=400, detail=f"Missing number_of_outs or width for item_id {item.item_id}.")
            order_working_width += item.number_of_outs * sheet_width

        order_meter_length = 0
        for item in data.items:
            if item.item_id == data.itemId_for_quantity:
                if item.item_type == "american_box":
                    sheet_length = self.db.query(AmericanBox).filter(AmericanBox.id == item.item_id).first().sheet_length
                elif item.item_type == "sheet_carton":
                    sheet_length = self.db.query(SheetCarton).filter(SheetCarton.id == item.item_id).first().sheet_length
                elif item.item_type == "rolls":
                    sheet_length = self.db.query(Rolls).filter(Rolls.id == item.item_id).first().sheet_length
                order_meter_length = (item.quantity / item.number_of_outs) * sheet_length
                break
        # order_meter_length = order_meter_length/100
        job_order = JobOrder(
            order_type=data.order_type,
            working_width=order_working_width,
            roll_width=order_working_width,
            meter_length=order_meter_length/100,
            calculated_weight=0,
            expected_trim_weight=data.expected_trim_weight,
            expected_trim_percentage=data.expected_trim_percentage,
        )

        self.db.add(job_order)
        self.db.commit()
        self.db.refresh(job_order)

        for client_id in data.client_ids:
            self.repo.add_client_link(client_id, job_order.id)

        for item in data.items:
            if item.item_id == data.itemId_for_quantity:
                calculated_quantity = item.quantity
            elif data.order_type == "double":
                #quantity for second item: (meter_length * outs) / sheet_length
                if item.item_type == "american_box":
                    sheet_length = self.db.query(AmericanBox).filter(AmericanBox.id == item.item_id).first().sheet_length
                elif item.item_type == "sheet_carton":
                    sheet_length = self.db.query(SheetCarton).filter(SheetCarton.id == item.item_id).first().sheet_length
                elif item.item_type == "rolls":
                    sheet_length = self.db.query(Rolls).filter(Rolls.id == item.item_id).first().sheet_length
                else:
                    continue
                calculated_quantity = int((order_meter_length * item.number_of_outs) / sheet_length)
            else:
                calculated_quantity = item.quantity
            timestamp = datetime.now().strftime("%Y%m%d%H")
            if item.item_type == "american_box":
                american_box = self.db.query(AmericanBox).filter(AmericanBox.id == item.item_id).first()
                junction_row = JobOrderAmericanBox(
                    job_order_id=job_order.id,
                    american_box_id=american_box.id,
                    unit_price = american_box.cost,
                    quantity=calculated_quantity,
                    number_of_outs=item.number_of_outs,
                    serial_number = f"ORD-1-{timestamp}-{job_order.id}-{american_box.id}"
                )
                flutes = self.db.query(Flut).filter(Flut.american_box_id == american_box.id).all()
            elif item.item_type == "sheet_carton":
                sheet = self.db.query(SheetCarton).filter(SheetCarton.id == item.item_id).first()
                junction_row = JobOrderSheetCarton(
                    job_order_id=job_order.id,
                    sheet_carton_id=sheet.id,
                    unit_price = sheet.cost,
                    quantity=calculated_quantity,
                    number_of_outs=item.number_of_outs,
                    serial_number = f"ORD-2-{timestamp}-{job_order.id}-{sheet.id}"
                )
                flutes = self.db.query(Flut).filter(Flut.sheet_carton_id == sheet.id).all()
            else:
                continue

            self.db.add(junction_row)
            self.db.flush()
            item_junction_id = junction_row.id

            for idx, flute in enumerate(flutes):
                rw = data.roll_width[idx % len(data.roll_width)]
                
                roll_width_in_meters = rw / 100  
                area_in_square_meters = order_meter_length * roll_width_in_meters
                
                weight_in_kg = (area_in_square_meters * flute.weight) / 1000
                
                if flute.layer_number % 2 == 0:
                    weight_in_kg = weight_in_kg * 1.4
                
                calculated_weight = weight_in_kg

                flut_roll = JobOrderFlutRoll(
                    job_order_id=job_order.id,          
                    flut_id=flute.id,
                    layer_number=flute.layer_number,    
                    american_box_id=item_junction_id if item.item_type == "american_box" else None,
                    sheet_carton_id=item_junction_id if item.item_type == "sheet_carton" else None
                    # roll_id=item_junction_id if item.item_type == "rolls" else None,
                )
                self.db.add(flut_roll)
                self.db.flush()

        total_calculated_weight = 0
        for layer_idx, flutes_rw_list in all_flutes_by_layer.items():
            total_weight = 0
            paper_type = None
            GSM = None

            for flute_id, layer_number, weight in flutes_rw_list:
                rw = data.roll_width[layer_idx % len(data.roll_width)]
                roll_width_in_meters = rw / 100
                area = order_meter_length * roll_width_in_meters
                w = (area * weight) / 1000
                if layer_number % 2 == 0:
                    w *= 1.4
                total_weight += w

                if paper_type is None:
                    flute_obj = self.db.query(Flut).filter(Flut.id == flute_id).first()
                    paper_type = flute_obj.paper_type
                    GSM = flute_obj.weight

            if data.order_type == "double":
                total_weight = total_weight/2
                
            layer_row = JobOrderLayers(
                job_order_id=job_order.id,
                layer_number=layer_idx+1,
                allocated_width=sum([data.roll_width[layer_idx % len(data.roll_width)] for _ in flutes_rw_list]),
                calculated_weight=(total_weight / 100),
                remaining_weight=(total_weight / 100),
                paper_type=paper_type,
                GSM=GSM
            )
            total_calculated_weight += (total_weight / 100)
            self.db.add(layer_row)

        job_order.calculated_weight = total_calculated_weight
        self.db.add(job_order)
        self.db.commit()
        self.db.refresh(job_order)

        self.db.commit()
        self.db.refresh(job_order)
        for order_portal in order_portals:
            order_portal.status = "Ordered"
            order_portal.job_order_id = job_order.id
         
        for order_portal in order_portals:
            junction = JobOrderPortal(
                job_order_id=job_order.id,
                order_portal_id=order_portal.id
            )
            self.db.add(junction)

        self.db.commit()
        job_order_items_out = []

        for item in data.items:
            if item.item_type == "american_box":
                junction = self.db.query(JobOrderAmericanBox)\
                    .options(joinedload(JobOrderAmericanBox.american_box))\
                    .filter(JobOrderAmericanBox.job_order_id == job_order.id,
                            JobOrderAmericanBox.american_box_id == item.item_id).first()
                
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.american_box_id == item.item_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]
                
                sheet_length = junction.american_box.sheet_length if junction.american_box else None
                sheet_width = junction.american_box.sheet_width if junction.american_box else None
                item_data = AmericanBoxOut.from_orm(junction.american_box) if junction.american_box else None
                
            elif item.item_type == "sheet_carton":
                junction = self.db.query(JobOrderSheetCarton)\
                    .options(joinedload(JobOrderSheetCarton.sheet_carton))\
                    .filter(JobOrderSheetCarton.job_order_id == job_order.id,
                            JobOrderSheetCarton.sheet_carton_id == item.item_id).first()
                
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.sheet_carton_id == item.item_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]
                
                sheet_length = junction.sheet_carton.sheet_length if junction.sheet_carton else None
                sheet_width = junction.sheet_carton.sheet_width if junction.sheet_carton else None
                item_data = SheetCartonOut.from_orm(junction.sheet_carton) if junction.sheet_carton else None
                
            else:  
                junction = self.db.query(JobOrderRolls)\
                    .options(joinedload(JobOrderRolls.roll))\
                    .filter(JobOrderRolls.job_order_id == job_order.id,
                            JobOrderRolls.roll_id == item.item_id).first()
                item_data = RollsOut.from_orm(junction.roll) if junction.roll else None

                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.roll_id == item.item_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]
                
                sheet_length = junction.roll.sheet_length if junction.roll else None
                sheet_width = junction.roll.roll_width if junction.roll else None

            flut_rolls_out = [
                FlutRollOut.from_orm(fr)
                for fr in self.db.query(JobOrderFlutRoll).filter(
                    (JobOrderFlutRoll.american_box_id == junction.id) |
                    (JobOrderFlutRoll.sheet_carton_id == junction.id) |
                    (JobOrderFlutRoll.roll_id == junction.id)
                ).all()
            ]
            

            job_order_items_out.append(JobOrderItemOut(
                id=junction.id,
                job_order_id=job_order.id,
                item_type=item.item_type,
                item_id=item.item_id,
                sheet_length=sheet_length,
                sheet_width=sheet_width,
                quantity=junction.quantity,
                number_of_outs=junction.number_of_outs if hasattr(junction, 'number_of_outs') else None,
                flut_rolls=flut_rolls_out,
                order_steps=steps,
                item_data= item_data,
                items=(
                    junction.american_box if item.item_type == "american_box" else
                    junction.sheet_carton if item.item_type == "sheet_carton" else
                    junction.rolls
                )
            ))
        
        return JobOrderResponse(
            id=job_order.id,
            order_type=job_order.order_type,
            working_width=job_order.working_width,
            meter_length=job_order.meter_length,
            calculated_weight=job_order.calculated_weight,
            status=job_order.status,
            progress=job_order.progress,
            started_at=job_order.started_at,
            ended_at=job_order.ended_at,
            expected_trim_weight=job_order.expected_trim_weight,
            expected_trim_percentage=job_order.expected_trim_percentage,
            job_order_layers=[
                JobOrderLayerOut.from_orm(layer)
                for layer in job_order.job_order_layers
            ],
            items=job_order_items_out,
            clients=[ClientOut.from_orm(c) for c in job_order.clients]
        )

    
    def get_job_order_layer(self, job_order_id: int, layer_number: int):
        result = self.repo.get_job_order_layer(job_order_id, layer_number)
        if not result:
            raise HTTPException(status_code=404, detail="layer not found")
        return result

    def get_job_order_layers(self, job_order_id: int):
        layers = self.repo.get_job_order_layers(job_order_id)
        if not layers:
            raise HTTPException(status_code=404, detail="layers not found")
        return layers

    def get_job_order_rolls(self, job_order_id: int):
        result = self.repo.get_unique_flut_rolls_by_job_order(job_order_id)
        if not result:
            raise HTTPException(status_code=404, detail="Job Order Rolls not found")
        return result
    
    
    def get_flute_roll_by_layer(self, job_order_id: int, layer: int):
        result = self.repo.get_flute_roll_by_layer(job_order_id, layer)
        if not result:
            raise HTTPException(status_code=404, detail="Flute Roll not found for the specified layer")
        return result
    
    def get_all_orders(self):
        orders = self.repo.get_all()
        if not orders:
            raise HTTPException(status_code=400, detail="no job orders found")
        return orders
    
    def _build_job_order_details(self, job_orders):
        result = []
        for job_order in job_orders:
            items = []
            american_boxes = self.db.query(JobOrderAmericanBox)\
                .filter(JobOrderAmericanBox.job_order_id == job_order.id).all()
            for box in american_boxes:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.american_box_id == box.american_box_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                american_box_data = (
                    AmericanBoxOut.from_orm(box.american_box)
                    if box.american_box else None
                )

                items.append(JobOrderItemOut(
                    id=box.id,
                    job_order_id=job_order.id,
                    item_type="american_box",
                    item_id=box.american_box_id,
                    sheet_length=box.american_box.sheet_length if box.american_box else None,
                    sheet_width=box.american_box.sheet_width if box.american_box else None,
                    quantity=box.quantity,
                    number_of_outs=box.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in box.flut_rolls],
                    order_steps=steps,
                    item_data=american_box_data
                ))

            sheet_cartons = self.db.query(JobOrderSheetCarton)\
                .filter(JobOrderSheetCarton.job_order_id == job_order.id).all()
            for sheet in sheet_cartons:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.sheet_carton_id == sheet.sheet_carton_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                sheet_carton_data = (
                    SheetCartonOut.from_orm(sheet.sheet_carton)
                    if sheet.sheet_carton else None
                )

                items.append(JobOrderItemOut(
                    id=sheet.id,
                    job_order_id=job_order.id,
                    item_type="sheet_carton",
                    item_id=sheet.sheet_carton_id,
                    sheet_length=sheet.sheet_carton.sheet_length if sheet.sheet_carton else None,
                    sheet_width=sheet.sheet_carton.sheet_width if sheet.sheet_carton else None,
                    quantity=sheet.quantity,
                    number_of_outs=sheet.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in sheet.flut_rolls],
                    order_steps=steps,
                    item_data=sheet_carton_data
                ))


            rolls = self.db.query(JobOrderRolls)\
                .filter(JobOrderRolls.job_order_id == job_order.id).all()
            for roll in rolls:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.roll_id == roll.roll_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                roll_data = (
                    RollsOut.from_orm(roll.roll)
                    if roll.roll else None
                )

                items.append(JobOrderItemOut(
                    id=roll.id,
                    job_order_id=job_order.id,
                    item_type="rolls",
                    item_id=roll.roll_id,
                    sheet_length=roll.roll.sheet_length if roll.roll else None,
                    sheet_width=roll.roll.roll_width if roll.roll else None,
                    quantity=roll.quantity,
                    number_of_outs=roll.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in roll.flut_rolls],
                    order_steps=steps,
                    item_data=roll_data
                ))

            result.append(JobOrderOut(
                id=job_order.id,
                order_type=job_order.order_type,
                working_width=job_order.working_width,
                meter_length=job_order.meter_length,
                status=job_order.status,
                progress=job_order.progress,
                started_at=job_order.started_at,
                ended_at=job_order.ended_at,
                items=items,
                clients=[ClientOut.from_orm(c) for c in job_order.clients]
            ))
        return result

    def get_pending_single_job_orders(self):
        job_orders = self.repo.get_pending_job_orders_by_type("single")
        if not job_orders:
            raise HTTPException(status_code=404, detail="No pending single job orders")
        return self._build_job_order_details(job_orders)


    def get_pending_double_job_orders(self):
        job_orders = self.repo.get_pending_job_orders_by_type("double")
        if not job_orders:
            raise HTTPException(status_code=404, detail="No pending double job orders")
        return self._build_job_order_details(job_orders)


    def get_job_order_response(self, job_order: JobOrder):
        job_order = (
            self.db.query(JobOrder)
            .options(
                selectinload(JobOrder.clients),
                selectinload(JobOrder.job_order_layers),
                selectinload(JobOrder.analytics),   
                selectinload(JobOrder.american_boxes)
                    .selectinload(JobOrderAmericanBox.american_box),
                selectinload(JobOrder.american_boxes)
                    .selectinload(JobOrderAmericanBox.flut_rolls),
                selectinload(JobOrder.sheet_cartons)
                    .selectinload(JobOrderSheetCarton.sheet_carton),
                selectinload(JobOrder.sheet_cartons)
                    .selectinload(JobOrderSheetCarton.flut_rolls),
                selectinload(JobOrder.rolls)
                    .selectinload(JobOrderRolls.roll),
                selectinload(JobOrder.rolls)
                    .selectinload(JobOrderRolls.flut_rolls),
                selectinload(JobOrder.production_lines)  
            )
            .filter(JobOrder.id == job_order.id)
            .first()
        )

        american_box_ids = [b.american_box_id for b in job_order.american_boxes if b.american_box_id]
        sheet_carton_ids = [s.sheet_carton_id for s in job_order.sheet_cartons if s.sheet_carton_id]
        roll_ids = [r.roll_id for r in job_order.rolls if r.roll_id]

        steps = (
            self.db.query(OrderStep)
            .filter(
                (OrderStep.american_box_id.in_(american_box_ids)) |
                (OrderStep.sheet_carton_id.in_(sheet_carton_ids)) |
                (OrderStep.roll_id.in_(roll_ids))
            )
            .order_by(OrderStep.step_order)
            .all()
        )

        steps_by_type = defaultdict(list)
        for s in steps:
            if s.american_box_id:
                steps_by_type[("american_box", s.american_box_id)].append(s)
            elif s.sheet_carton_id:
                steps_by_type[("sheet_carton", s.sheet_carton_id)].append(s)
            elif s.roll_id:
                steps_by_type[("rolls", s.roll_id)].append(s)

        production_lines_by_step_id = {
            pl.step_id: pl for pl in job_order.production_lines
        }

        items = []

        for box in job_order.american_boxes:
            steps_for_box = [
                OrderStepResponse.from_orm(s) for s in steps_by_type[("american_box", box.american_box_id)]
            ]
            for step_resp in steps_for_box:
                step_resp.production_line = (
                    ProductionLineOut.from_orm(production_lines_by_step_id.get(step_resp.id))
                    if production_lines_by_step_id.get(step_resp.id) else None
                )

            items.append(JobOrderItemOut(
                id=box.id,
                job_order_id=job_order.id,
                item_type="american_box",
                item_id=box.american_box_id,
                serial=getattr(box, "serial_number", None), 
                sheet_length=getattr(box.american_box, "sheet_length", None),
                sheet_width=getattr(box.american_box, "sheet_width", None),
                quantity=box.quantity,
                produced_weight=getattr(box, "produced_weight", None) or getattr(box.american_box, "produced_weight", 0),
                total_waste=getattr(box, "total_waste", None) or getattr(box.american_box, "total_waste", 0),
                number_of_outs=box.number_of_outs,
                flut_rolls=[FlutRollOut.from_orm(fr) for fr in box.flut_rolls],
                order_steps=steps_for_box,
                item_data=AmericanBoxOut.from_orm(box.american_box) if box.american_box else None
            ))

        for sheet in job_order.sheet_cartons:
            steps_for_sheet = [
                OrderStepResponse.from_orm(s) for s in steps_by_type[("sheet_carton", sheet.sheet_carton_id)]
            ]
            for step_resp in steps_for_sheet:
                step_resp.production_line = (
                    ProductionLineOut.from_orm(production_lines_by_step_id.get(step_resp.id))
                    if production_lines_by_step_id.get(step_resp.id) else None
                )

            items.append(JobOrderItemOut(
                id=sheet.id,
                job_order_id=job_order.id,
                item_type="sheet_carton",
                item_id=sheet.sheet_carton_id,
                serial=getattr(sheet, "serial_number", None),  
                sheet_length=getattr(sheet.sheet_carton, "sheet_length", None),
                sheet_width=getattr(sheet.sheet_carton, "sheet_width", None),
                quantity=sheet.quantity,
                produced_weight=getattr(sheet, "produced_weight", None) or getattr(sheet.sheet_carton, "produced_weight", 0),
                total_waste=getattr(sheet, "total_waste", None) or getattr(sheet.sheet_carton, "total_waste", 0),
                number_of_outs=sheet.number_of_outs,
                flut_rolls=[FlutRollOut.from_orm(fr) for fr in sheet.flut_rolls],
                order_steps=steps_for_sheet,
                item_data=SheetCartonOut.from_orm(sheet.sheet_carton) if sheet.sheet_carton else None
            ))

        for roll in job_order.rolls:
            steps_for_roll = [
                OrderStepResponse.from_orm(s) for s in steps_by_type[("rolls", roll.roll_id)]
            ]
            for step_resp in steps_for_roll:
                step_resp.production_line = (
                    ProductionLineOut.from_orm(production_lines_by_step_id.get(step_resp.id))
                    if production_lines_by_step_id.get(step_resp.id) else None
                )

            items.append(JobOrderItemOut(
                id=roll.id,
                job_order_id=job_order.id,
                item_type="rolls",
                item_id=roll.roll_id,
                serial=getattr(roll, "serial_number", None),  
                sheet_length=getattr(roll.roll, "sheet_length", None),
                sheet_width=getattr(roll.roll, "roll_width", None),
                quantity=roll.quantity,
                produced_weight=getattr(roll, "produced_weight", None) or getattr(roll.roll, "produced_weight", 0),
                total_waste=getattr(roll, "total_waste", None) or getattr(roll.roll, "total_waste", 0),
                flut_rolls=[FlutRollOut.from_orm(fr) for fr in roll.flut_rolls],
                order_steps=steps_for_roll,
                item_data=RollsOut.from_orm(roll.roll) if roll.roll else None
            ))

        return JobOrderResponse(
            id=job_order.id,
            order_type=job_order.order_type,
            working_width=job_order.working_width,
            meter_length=job_order.meter_length,
            calculated_weight=job_order.calculated_weight,

            total_produced_weight=job_order.total_produced_weight,
            total_waste_weight=job_order.total_waste_weight,
            total_trim_waste=job_order.total_trim_waste,

            status=job_order.status,
            progress=job_order.progress,
            started_at=job_order.started_at,
            ended_at=job_order.ended_at,

            items=items,
            clients=[ClientOut.from_orm(c) for c in job_order.clients],
            job_order_layers=job_order.job_order_layers,
            analytics=(
                JobOrderAnalyticsOut.from_orm(job_order.analytics)
                if job_order.analytics else None
            ),
        )


    def get_pending_job_orders(self):
        pending_orders = self.db.query(JobOrder).filter(JobOrder.status == 'pending').all()
        result = []

        for job_order in pending_orders:
            items = []

            american_boxes = self.db.query(JobOrderAmericanBox)\
                .filter(JobOrderAmericanBox.job_order_id == job_order.id).all()

            for box in american_boxes:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.american_box_id == box.american_box_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                american_box_data = (
                    AmericanBoxOut.from_orm(box.american_box)
                    if box.american_box else None
                )

                items.append(JobOrderItemOut(
                    id=box.id,
                    job_order_id=job_order.id,
                    item_type="american_box",
                    item_id=box.american_box_id,
                    sheet_length=box.american_box.sheet_length if box.american_box else None,
                    sheet_width=box.american_box.sheet_width if box.american_box else None,
                    quantity=box.quantity,
                    number_of_outs=box.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in box.flut_rolls],
                    order_steps=steps,
                    item_data=american_box_data
                ))

            sheet_cartons = self.db.query(JobOrderSheetCarton)\
                .filter(JobOrderSheetCarton.job_order_id == job_order.id).all()

            for sheet in sheet_cartons:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.sheet_carton_id == sheet.sheet_carton_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                sheet_carton_data = (
                    SheetCartonOut.from_orm(sheet.sheet_carton)
                    if sheet.sheet_carton else None
                )

                items.append(JobOrderItemOut(
                    id=sheet.id,
                    job_order_id=job_order.id,
                    item_type="sheet_carton",
                    item_id=sheet.sheet_carton_id,
                    sheet_length=sheet.sheet_carton.sheet_length if sheet.sheet_carton else None,
                    sheet_width=sheet.sheet_carton.sheet_width if sheet.sheet_carton else None,
                    quantity=sheet.quantity,
                    number_of_outs=sheet.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in sheet.flut_rolls],
                    order_steps=steps,
                    item_data=sheet_carton_data
                ))

            rolls = self.db.query(JobOrderRolls)\
                .filter(JobOrderRolls.job_order_id == job_order.id).all()

            for roll in rolls:
                order_steps = self.db.query(OrderStep)\
                    .filter(OrderStep.roll_id == roll.roll_id)\
                    .order_by(OrderStep.step_order).all()
                steps = [OrderStepResponse.from_orm(s) for s in order_steps]

                roll_data = (
                    RollsOut.from_orm(roll.roll)
                    if roll.roll else None
                )

                items.append(JobOrderItemOut(
                    id=roll.id,
                    job_order_id=job_order.id,
                    item_type="rolls",
                    item_id=roll.roll_id,
                    sheet_length=roll.roll.sheet_length if roll.roll else None,
                    sheet_width=roll.roll.roll_width if roll.roll else None,
                    quantity=roll.quantity,
                    number_of_outs=roll.number_of_outs,
                    flut_rolls=[FlutRollOut.from_orm(fr) for fr in roll.flut_rolls],
                    order_steps=steps,
                    item_data=roll_data
                ))

            result.append(JobOrderOut(
                id=job_order.id,
                order_type=job_order.order_type,
                working_width=job_order.working_width,
                meter_length=job_order.meter_length,
                status=job_order.status,
                progress=job_order.progress,
                started_at=job_order.started_at,
                ended_at=job_order.ended_at,
                items=items,
                clients=[ClientOut.from_orm(c) for c in job_order.clients]
            ))

        return result
    
    def get_single_job_orders(self):
        result = self.db.query(JobOrder).filter(JobOrder.order_type == 'single').all()
        if not result:
            raise HTTPException(status_code=400, detail="no single job orders")
        return result

    def get_double_job_orders(self):
        result = self.db.query(JobOrder).filter(JobOrder.order_type == 'double').all()
        if not result:
            raise HTTPException(status_code=400, detail="no double job orders")
        return result

    def create_roll_job_order(self, data: RollJobOrderCreate):
        roll = self.db.query(Rolls).filter(Rolls.id == data.roll_id).first()
        if not roll:
            raise HTTPException(status_code=404, detail="Roll not found.")

        fluts = self.db.query(Flut).filter(Flut.roll_id == roll.id).all()
        if not fluts:
            raise HTTPException(status_code=400, detail="Roll has no associated fluts.")

        order_portals = self.db.query(OrderPortal).filter(OrderPortal.id.in_(data.order_portal_ids)).all()
        if len(order_portals) != len(data.order_portal_ids):
            found_ids = {p.id for p in order_portals}
            missing_ids = [oid for oid in data.order_portal_ids if oid not in found_ids]

        job_order = JobOrder(
            order_type="single",
            working_width=roll.roll_width,
            meter_length=data.meter_length,
            calculated_weight=0
        )
        self.db.add(job_order)
        self.db.commit()
        self.db.refresh(job_order)

        total_weight = 0
        for idx, layer in enumerate(fluts):
            rw = data.roll_width[idx % len(data.roll_width)]
            roll_width_in_meters = rw / 100
            area_in_square_meters = data.meter_length * roll_width_in_meters

            layer_weight = (area_in_square_meters * layer.weight) / 1000
            if layer.layer_number % 2 == 0:
                layer_weight *= 1.4

            total_weight += layer_weight

            job_order_layer = JobOrderLayers(
                job_order_id=job_order.id,
                layer_number=layer.layer_number,
                allocated_width=rw,
                calculated_weight=layer_weight,
                remaining_weight=layer_weight,
                paper_type=layer.paper_type,
                GSM=layer.weight
            )
            self.db.add(job_order_layer)

        job_order.calculated_weight = total_weight

        for client_id in data.client_ids:
            self.repo.add_client_link(client_id, job_order.id)
        timestamp = datetime.now().strftime("%Y%m%d%H")
        job_order_roll = JobOrderRolls(
            job_order_id=job_order.id,
            roll_id=roll.id,
            quantity=data.quantity,
            unit_price = roll.cost,
            serial_number = f"ORD-3-{timestamp}-{job_order.id}-{roll.id}",
        )
        self.db.add(job_order_roll)
        self.db.commit()
        self.db.refresh(job_order_roll)

        for order_portal in order_portals:
            order_portal.status = "Ordered"
            order_portal.job_order_id = job_order.id
         
        for order_portal in order_portals:
            junction = JobOrderPortal(
                job_order_id=job_order.id,
                order_portal_id=order_portal.id
            )
            self.db.add(junction)

        self.db.commit()
        job_order_items_out = []
        flut_rolls_out = [
            FlutRollOut.from_orm(fr)
            for fr in self.db.query(JobOrderFlutRoll).filter(
                JobOrderFlutRoll.roll_id == job_order_roll.id
            ).all()
        ]

        job_order_items_out.append(
            JobOrderItemOut(
                id=job_order_roll.id,
                job_order_id=job_order.id,
                item_type="rolls",
                item_id=roll.id,
                sheet_length=0,
                sheet_width=roll.roll_width,
                quantity=job_order_roll.quantity,
                number_of_outs=0,  
                flut_rolls=flut_rolls_out,
                order_steps=[],  
                item_data=RollsOut.from_orm(roll),
                items=roll,
                serial=job_order_roll.serial_number
            )
        )

        self.db.refresh(job_order)
        layers_out = [JobOrderLayerOut.from_orm(layer) for layer in job_order.job_order_layers]
        clients_out = [ClientOut.from_orm(c) for c in job_order.clients]

        return JobOrderResponse(
            id=job_order.id,
            order_type=job_order.order_type,
            working_width=job_order.working_width,
            meter_length=job_order.meter_length,
            calculated_weight=job_order.calculated_weight,
            status=job_order.status,
            progress=job_order.progress,
            started_at=job_order.started_at,
            ended_at=job_order.ended_at,
            job_order_layers=layers_out,
            items=job_order_items_out,
            clients=clients_out
        )

    def get_job_order(self, order_id: int):
        order = self.repo.get_by_id(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Job Order not found")
        return order

    def get_inventory_rolls(self, working_width: float, paper_type: str, gsm: float):
        query = self.db.query(RawMaterialsSummary, Supplier).join(
            Supplier, Supplier.id == RawMaterialsSummary.supp_id
        ).filter(
            RawMaterialsSummary.roll_width >= working_width,
            func.lower(RawMaterialsSummary.paper_type) == paper_type.lower(),
            RawMaterialsSummary.gsm == gsm,
            RawMaterialsSummary.quantity > 0
        ).order_by(
            RawMaterialsSummary.roll_width.asc(),
            RawMaterialsSummary.quantity.desc()
        )

        results = query.all()

        if not results:
            raise HTTPException(
                status_code=404,
                detail=f"No sufficient rolls found for working_width={working_width}, paper_type={paper_type}, gsm={gsm}"
            )

        rolls = []
        for rms, supp in results:
            rolls.append({
                "id": rms.id,
                "category": rms.category,
                "degree": rms.degree,
                "paper_type": rms.paper_type,
                "roll_width": rms.roll_width,
                "gsm": rms.gsm,
                "quantity": rms.quantity,
                "weight": rms.weight,
                "supp_id": rms.supp_id,
                "supplier": {
                    "id": supp.id,
                    "supplier_name": supp.supplier_name,
                    "contact_email": supp.contact_email,
                    "phone": supp.phone,
                    "address": supp.address
                }
            })

        return rolls

    def get_all(self):
        orders = self.repo.get_all()
        if not orders:
            raise HTTPException(status_code=400, detail="no job orders found")
        return orders or []  

    def get_active(self):
        orders = self.repo.get_active_orders()
        if not orders:
            raise HTTPException(status_code=400, detail="no active job orders found")
        return orders or []
  
    def associate_roll_with_job_order_layer(
        self,
        job_order_id: int,
        associations: List[RollAssociationItem]
    ):
        results = []

        job_order = (
            self.db.query(JobOrder)
            .filter(JobOrder.id == job_order_id)
            .first()
        )
        if not job_order:
            raise HTTPException(status_code=404, detail="Job order not found")

        try:
            for item in associations:
                layer_number = item.flute_number
                paper_roll_serial = item.paper_roll_serial
                layer = (
                    self.db.query(JobOrderLayers)
                    .filter(
                        JobOrderLayers.job_order_id == job_order_id,
                        JobOrderLayers.layer_number == layer_number
                    )
                    .first()
                )
                if not layer:
                    raise HTTPException(
                        status_code=404,
                        detail=f"Layer {layer_number} not found"
                    )

                if layer.remaining_weight <= 0:
                    raise HTTPException(
                        status_code=400,
                        detail=f"Layer {layer_number} already fully allocated"
                    )

                paper_roll = (
                    self.db.query(PaperRoll)
                    .filter(
                        PaperRoll.serial_number == paper_roll_serial,
                        PaperRoll.status =="available",
                        PaperRoll.weight > 0
                    )
                    .with_for_update()
                    .first()
                )

                if not paper_roll:
                    raise HTTPException(
                        status_code=404,
                        detail=f"Paper roll '{paper_roll_serial}' not available"
                    )

                raw_material_summary = (
                    self.db.query(RawMaterialsSummary)
                    .filter(RawMaterialsSummary.id == paper_roll.summary_id)
                    .with_for_update()
                    .first()
                )

                if paper_roll.paper_type.lower() != layer.paper_type.lower():
                    raise HTTPException(
                        status_code=400,
                        detail=(
                            f"Paper type mismatch for layer {layer_number}: "
                            f"expected '{layer.paper_type}', got '{paper_roll.paper_type}'"
                        )
                    )

                if paper_roll.gsm != layer.GSM:
                    raise HTTPException(
                        status_code=400,
                        detail=(
                            f"GSM mismatch for layer {layer_number}: "
                            f"expected '{layer.GSM}', got '{paper_roll.gsm}'"
                        )
                    )

                assign_weight = min(layer.remaining_weight, paper_roll.weight)

                layer.remaining_weight -= assign_weight
                paper_roll.weight -= assign_weight
                raw_material_summary.weight -= assign_weight

                was_used = paper_roll.status == "used"

                if paper_roll.weight-assign_weight <= 0:
                    paper_roll.status = "used"
                    if not was_used:
                        raw_material_summary.quantity -= 1
                else:
                    paper_roll.status = "need to be returned"

                self.db.add(layer)
                self.db.add(paper_roll)
                self.db.add(raw_material_summary)

                association = FlutRollPaperAssociations(
                    job_order_layer_id=layer.id,
                    paper_roll_id=paper_roll.id,
                    allocated_weight=assign_weight,
                    weight_for_return=max(0.0, paper_roll.weight),
                    serial_number=paper_roll.serial_number,
                    job_order_id=job_order_id,
                    layer_number=layer_number,
                )

                self.db.add(association)

                results.append({
                    "layer_number": layer_number,
                    "paper_roll_serial": paper_roll.serial_number,
                    "allocated_weight": assign_weight,
                    "remaining_layer_weight": layer.remaining_weight,
                    "remaining_paper_roll_weight": paper_roll.weight
                })

            layers = (
                self.db.query(JobOrderLayers)
                .filter(JobOrderLayers.job_order_id == job_order_id)
                .all()
            )

            message = "Paper roll associated successfully"

            if layers and all(layer.remaining_weight == 0 for layer in layers):
                if job_order.status.lower() == "pending":
                    job_order.status = "in progress"
                    job_order.started_at = datetime.now(timezone.utc)
                    self.db.add(job_order)

                    linked_portals = (
                        self.db.query(OrderPortal)
                        .join(
                            JobOrderPortal,
                            JobOrderPortal.order_portal_id == OrderPortal.id
                        )
                        .filter(JobOrderPortal.job_order_id == job_order_id)
                        .all()
                    )

                    for portal in linked_portals:
                        portal.status = "in progress"
                        self.db.add(portal)

                    message = "Job Order Activated Successfully"

            self.db.commit()
            self.db.refresh(job_order)

            return {
                "message": message,
                "job_order_id": job_order.id,
                "results": results,
                "total_remaining_weight": sum(l.remaining_weight for l in layers)
            }

        except Exception:
            self.db.rollback()
            raise


    def delete_job_order(self, job_order_id: int):
        job_order = self.db.query(JobOrder).filter(JobOrder.id == job_order_id).first()
        if not job_order:
            raise HTTPException(status_code=404, detail="Job order not found")
        try:
            self.repo.delete_job_order(job_order_id)
            return {"detail": "Job order deleted successfully"}
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=f"Error deleting job order: {str(e)}")
