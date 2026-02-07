
from http.client import HTTPException
from sqlalchemy.orm import Session
from domains.job_order.models.job_order import JobOrder
from domains.client.models.client_job_orders import ClientJobOrder
from domains.job_order.models.job_order_flut_rolls import JobOrderFlutRoll
from domains.inventory.models.paper_roll import PaperRoll
from domains.inventory.models.raw_materials import RawMaterial
from domains.job_order.models.flut_roll_paper_associations import FlutRollPaperAssociations
from domains.items.models.flut import Flut
from shared.base import BaseRepository
from domains.job_order.models.job_order_layers import JobOrderLayers
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_portal import JobOrderPortal


class JobOrderRepository(BaseRepository[JobOrder]):
    def __init__(self, db: Session):
        super().__init__(JobOrder, db)


    def add_client_link(self, client_id: int, job_order_id: int):
        link = ClientJobOrder(client_id=client_id, job_order_id=job_order_id)
        self.db.add(link)
        return link

    def add_junction(self, junction_row):
        self.db.add(junction_row)
        return junction_row

    def get_flut_rolls_by_job_order(self, job_order_id: int):
        return (
            self.db.query(JobOrderFlutRoll, Flut, PaperRoll).
            join(Flut, JobOrderFlutRoll.flut_id == Flut.id).
            outerjoin(PaperRoll, JobOrderFlutRoll.paper_roll_id == PaperRoll.id).
            filter(JobOrderFlutRoll.job_order_id == job_order_id)
            .all()
        )
    
    def get_unique_flut_rolls_by_job_order(self, job_order_id: int):
        return (
            self.db.query(JobOrderFlutRoll, Flut, PaperRoll).
            join(Flut, JobOrderFlutRoll.flut_id == Flut.id).
            outerjoin(PaperRoll, JobOrderFlutRoll.paper_roll_id == PaperRoll.id).
            filter(JobOrderFlutRoll.job_order_id == job_order_id).
            distinct(
                JobOrderFlutRoll.job_order_id,
                JobOrderFlutRoll.layer_number,
                JobOrderFlutRoll.serial_number
            )
            .all()
        )
    
    def get_job_order_layer(self, job_order_id: int, layer_number: int):
        layer = (
            self.db.query(JobOrderLayers)
            .filter(JobOrderLayers.job_order_id == job_order_id, JobOrderLayers.layer_number == layer_number)
            .first()
        )
        if not layer:
            raise HTTPException(status_code=404, detail="Layer not found")
        _ = layer.roll_associations
        return layer
        
    
    def get_job_order_layers(self, job_order_id: int):
        layers = self.db.query(JobOrderLayers).filter(JobOrderLayers.job_order_id == job_order_id).all()
        return layers
    


    def get_flute_roll_by_layer(self, job_order_id: int, layer_number: int):
        return (
            self.db.query(FlutRollPaperAssociations, Flut, PaperRoll).
            join(Flut, FlutRollPaperAssociations.flute_id == Flut.id).
            outerjoin(PaperRoll, FlutRollPaperAssociations.paper_roll_id == PaperRoll.id).
            filter(FlutRollPaperAssociations.job_order_id == job_order_id, FlutRollPaperAssociations.layer_number == layer_number).
            distinct(
                FlutRollPaperAssociations.job_order_id,
                FlutRollPaperAssociations.layer_number,
                FlutRollPaperAssociations.serial_number
            )
            .all()
        )

    def add_flut_roll_association(self, association: JobOrderFlutRoll):
        self.db.add(association)
        return association

    def save_changes(self):
        self.db.commit()

    def get_by_id(self, order_id: int):
        return self.db.query(JobOrder).filter(JobOrder.id == order_id).first()
    
    def get_rolls(self, working_width: float, paper_type: str, supplier: str, gsm: float):
        return (
            self.db.query(PaperRoll)
            .join(RawMaterial, PaperRoll.raw_id == RawMaterial.id)
            .filter(
                PaperRoll.roll_width >= working_width,
                PaperRoll.paper_type == paper_type,
                RawMaterial.supplier_name == supplier,
                PaperRoll.gsm == gsm
            )
            .all()
        )

    def get_active_orders(self):
        return self.db.query(JobOrder).filter(JobOrder.status == "active").all()
    
    def get_pending_job_orders_by_type(self, order_type: str):
        return (
            self.db.query(JobOrder)
            .filter(
                JobOrder.status == "pending",
                JobOrder.order_type == order_type
            )
            .all()
        )
    

    def delete_job_order(self, job_order_id: int):
        self.db.query(FlutRollPaperAssociations)\
            .filter(FlutRollPaperAssociations.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrderFlutRoll)\
            .filter(JobOrderFlutRoll.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrderLayers)\
            .filter(JobOrderLayers.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrderAmericanBox)\
            .filter(JobOrderAmericanBox.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrderSheetCarton)\
            .filter(JobOrderSheetCarton.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrderRolls)\
            .filter(JobOrderRolls.job_order_id == job_order_id)\
            .delete(synchronize_session=False)
        
        self.db.query(ClientJobOrder)\
            .filter(ClientJobOrder.job_order_id == job_order_id)\
            .delete(synchronize_session=False)
     
        self.db.query(JobOrderPortal)\
            .filter(JobOrderPortal.job_order_id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.query(JobOrder)\
            .filter(JobOrder.id == job_order_id)\
            .delete(synchronize_session=False)

        self.db.commit()