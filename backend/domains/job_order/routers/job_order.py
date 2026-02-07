from http.client import HTTPException
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, logger
from sqlalchemy.orm import Session
from core.database import get_db
from domains.job_order.models.job_order import JobOrder
from domains.items.schemas.flut import FlutOut
from domains.job_order.schemas.flut_roll_paper_associations import FlutRollPaperAssociationOut, RollAssociationRequest
from domains.job_order.schemas.job_order import JobOrderCreate, JobOrderFlutRollOut, JobOrderOut, JobOrderResponse, RollJobOrderCreate, JobOrderOnlyOut
from domains.job_order.services.job_order_service import JobOrderService
from domains.inventory.schemas.paper_roll import PaperRollOut
from domains.inventory.schemas.raw_materials_summary import RawMaterialsSummaryResponse
import time
import logging
from domains.job_order.schemas.job_order_layer import JobOrderLayerOut, JobOrderLayerOutWithROlls
from core.jwt_handler import check_any_resource_permission, get_current_admin
from domains.employee.models.employee import Employee

router = APIRouter(dependencies=[Depends(check_any_resource_permission(["job order", "orders", "activate job order"]))])

@router.post("/", response_model=JobOrderResponse)  
def create_job_order(data: JobOrderCreate, db: Session = Depends(get_db)):
    return JobOrderService(db).create_job_order(data)  


@router.post("/roll_job_order", response_model=JobOrderResponse)
def create_roll_job_order(data: RollJobOrderCreate, db: Session = Depends(get_db)):
    return JobOrderService(db).create_roll_job_order(data)



@router.post("/{job_order_id}/associate-roll")
def associate_rolls_with_flutes(
    job_order_id: int,
    request: RollAssociationRequest,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["job order","activate job order"]))
):
    service = JobOrderService(db)
    try:
        result = service.associate_roll_with_job_order_layer(
            job_order_id=job_order_id,
            associations=request.associations
            
        )
        return result
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
logger = logging.getLogger(__name__)

@router.get("/", response_model=List[JobOrderResponse])
def get_all(db: Session = Depends(get_db)):
    start_total = time.perf_counter()

    job_orders = db.query(JobOrder).all()
    results = []

    for j in job_orders:
        start_job = time.perf_counter()
        result = JobOrderService(db).get_job_order_response(j)
        end_job = time.perf_counter()

        logger.info(f"JobOrder ID {j.id} processed in {end_job - start_job:.3f} seconds")
        results.append(result)

    end_total = time.perf_counter()
    total_time = end_total - start_total
    print(f"Total fetching + processing time: {total_time:.3f} seconds for {len(job_orders)} job orders")

    return results

@router.get("/get-all", response_model=List[JobOrderOnlyOut])
def get_all_orders(db:Session = Depends(get_db),current_user: Employee = Depends(check_any_resource_permission(["job order", "activate job order"]))):
    return JobOrderService(db).get_all_orders()

@router.get("/single", response_model=List[JobOrderOnlyOut])
def get_single_job_orders(db: Session = Depends(get_db)):
    return JobOrderService(db).get_single_job_orders()

@router.get("/double", response_model=List[JobOrderOnlyOut])
def get_double_job_orders(db: Session = Depends(get_db)):
    return JobOrderService(db).get_double_job_orders()

@router.get("/pending", response_model=List[JobOrderResponse])
def get_pending_job_orders(db: Session = Depends(get_db)):
    return JobOrderService(db).get_pending_job_orders()

@router.get("/pending-single", response_model=List[JobOrderResponse])
def get_pending_single_job_orders(db: Session = Depends(get_db)):
    return JobOrderService(db).get_pending_single_job_orders()

@router.get("/pending-double", response_model=List[JobOrderResponse])
def get_pending_double_job_orders(db: Session = Depends(get_db)):
    return JobOrderService(db).get_pending_double_job_orders()

@router.get("/sufficient_rolls", response_model=List[RawMaterialsSummaryResponse])
def get_sufficient_rolls(
    working_width: float = Query(..., gt=0, description="Required working width"),
    paper_type: str = Query(..., min_length=1),
    gsm: float = Query(..., gt=0),
    db: Session = Depends(get_db),
    current_user: Employee = Depends(check_any_resource_permission(["job order"]))
):

    return JobOrderService(db).get_inventory_rolls(
        working_width=working_width,
        paper_type=paper_type,
        gsm=gsm
    )

@router.get("/job-orders/{job_order_id}/flut-rolls", response_model=List[JobOrderFlutRollOut])
def get_flut_rolls(job_order_id: int, db: Session = Depends(get_db)):
    service = JobOrderService(db)
    result = service.get_job_order_rolls(job_order_id) 

    if not result:
        raise HTTPException(status_code=404, detail="No flut rolls found for this job order")

    response = []
    for flut_roll, flut, paper_roll in result:
        response.append(JobOrderFlutRollOut(
            id=flut_roll.id,
            layer_number=flut_roll.layer_number,
            remaining_weight=flut_roll.remaining_weight,
            calculated_weight=flut_roll.calculated_weight,
            waste_weight=flut_roll.waste_weight,
            weight_for_return=flut_roll.weight_for_return,
            flut=FlutOut.from_orm(flut) if flut else None,
            paper_roll=PaperRollOut.from_orm(paper_roll) if paper_roll else None
        ))

    return response

@router.get("/flute-roll/{layer_number}", response_model=List[FlutRollPaperAssociationOut])
def get_flute_roll_by_layer(job_order_id: int, layer_number: int, db: Session = Depends(get_db)):
    service = JobOrderService(db)
    result = service.get_flute_roll_by_layer(job_order_id, layer_number)
    response = []
    for association, flut, paper_roll in result:
        response.append(FlutRollPaperAssociationOut(
            id=association.id,
            layer_number=association.layer_number,
            waste_weight=association.waste_weight,
            weight_for_return=association.weight_for_return,
            serial_number=association.serial_number,
            allocated_weight=association.allocated_weight,
            created_at=association.created_at,
            job_order_id=association.job_order_id,
            flute_id=association.flute_id,
            paper_roll_id=association.paper_roll_id,
            job_order_flut_roll_id=association.job_order_flut_roll_id,
            
            flut=FlutOut.from_orm(flut) if flut else None,
            paper_roll=PaperRollOut.from_orm(paper_roll) if paper_roll else None
        ))

    return response

@router.get("/{order_id}", response_model=JobOrderResponse)
def get_job_order(order_id: int, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["job order", "orders", "activate job order"]))):
    start_time = time.perf_counter() 

    job_order = db.query(JobOrder).get(order_id)
    if not job_order:
        raise HTTPException(status_code=404, detail="Job order not found")

    response = JobOrderService(db).get_job_order_response(job_order)

    end_time = time.perf_counter() 
    duration = end_time - start_time

    print(f"Endpoint execution time: {duration:.3f} seconds")  

    return response


@router.get("/job-order-layers/{job_order_id}/{layer_number}", response_model=JobOrderLayerOutWithROlls)
def get_job_order_layer(job_order_id: int, layer_number: int, db: Session = Depends(get_db), current_user: Employee = Depends(check_any_resource_permission(["job order", "activate job order"]))):
    service = JobOrderService(db)
    layer = service.get_job_order_layer(job_order_id, layer_number)
    if not layer:
        raise HTTPException(status_code=404, detail="Layer not found")
    return layer

@router.get("/job-order-layers/{job_order_id}", response_model=List[JobOrderLayerOut])
def get_job_order_layers(job_order_id: int, db: Session = Depends(get_db)):
    service = JobOrderService(db)
    layers = service.get_job_order_layers(job_order_id)
    if not layers:
        raise HTTPException(status_code=404, detail="Layer not found")
    return layers

@router.delete("/{job_order_id}")
def delete_job_order(
    job_order_id: int, 
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_admin)
):
    service = JobOrderService(db)
    return service.delete_job_order(job_order_id)