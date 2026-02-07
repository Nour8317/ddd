from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from datetime import datetime
from domains.job_order.models.job_order import JobOrder
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox

class DashboardRepository:
    @staticmethod
    def get_total_production_weight(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.sum(JobOrder.total_produced_weight)).filter(
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()

    @staticmethod
    def get_total_job_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrder.id)).filter(
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()
    
    @staticmethod
    def get_total_american_box_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrderAmericanBox.id)).filter(
            JobOrderAmericanBox.created_at.between(start_date, end_date)
        ).scalar()
    
    @staticmethod
    def get_total_sheet_carton_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrderSheetCarton.id)).filter(
            JobOrderSheetCarton.created_at.between(start_date, end_date)
        ).scalar()
    
    @staticmethod
    def get_total_rolls_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrderRolls.id)).filter(
            JobOrderRolls.created_at.between(start_date, end_date)
        ).scalar()
    
    @staticmethod
    def pending_job_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrder.id)).filter(
            JobOrder.status == "pending",
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()
    
    @staticmethod
    def get_inprogress_job_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrder.id)).filter(
            JobOrder.status == "in progress",
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()

    @staticmethod
    def get_completed_job_orders(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.count(JobOrder.id)).filter(
            JobOrder.status == "completed",
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()

    @staticmethod
    def get_total_waste(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.sum(JobOrder.total_waste_weight)).filter(
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()
    @staticmethod
    def get_total_trim_waste(db: Session, start_date: datetime, end_date: datetime):
        return db.query(func.sum(JobOrder.total_trim_waste)).filter(
            JobOrder.created_at.between(start_date, end_date)
        ).scalar()

    @staticmethod
    def get_uncompleted_orders(db: Session, start_date: datetime, end_date: datetime):
        total_uncompleted_orders = 0
        total_uncompleted_orders += db.query(JobOrderAmericanBox).filter(
            JobOrderAmericanBox.status != 'shipped',
            JobOrderAmericanBox.created_at.between(start_date, end_date)
        ).count()
        total_uncompleted_orders += db.query(JobOrderSheetCarton).filter(
            JobOrderSheetCarton.status != 'shipped',
            JobOrderSheetCarton.created_at.between(start_date, end_date)
        ).count()
        total_uncompleted_orders += db.query(JobOrderRolls).filter(
            JobOrderRolls.status != 'shipped',
            JobOrderRolls.created_at.between(start_date, end_date)
        ).count()
        return total_uncompleted_orders

    @staticmethod
    def get_total_stored_orders(db: Session, start_date: datetime, end_date: datetime):
        total_stored_orders = 0
        total_stored_orders += db.query(JobOrderAmericanBox).filter(
            JobOrderAmericanBox.status == 'stored',
            JobOrderAmericanBox.created_at.between(start_date, end_date)
        ).count()
        total_stored_orders += db.query(JobOrderSheetCarton).filter(
            JobOrderSheetCarton.status == 'stored',
            JobOrderSheetCarton.created_at.between(start_date, end_date)
        ).count()
        total_stored_orders += db.query(JobOrderRolls).filter(
            JobOrderRolls.status == 'stored',
            JobOrderRolls.created_at.between(start_date, end_date)
        ).count()
        return total_stored_orders

    @staticmethod
    def get_total_shipped_orders(db: Session, start_date: datetime, end_date: datetime):
        total_shipped_orders = 0
        total_shipped_orders += db.query(JobOrderAmericanBox).filter(
            JobOrderAmericanBox.status == 'shipped',
            JobOrderAmericanBox.created_at.between(start_date, end_date)
        ).count()
        total_shipped_orders += db.query(JobOrderSheetCarton).filter(
            JobOrderSheetCarton.status == 'shipped',
            JobOrderSheetCarton.created_at.between(start_date, end_date)
        ).count()
        total_shipped_orders += db.query(JobOrderRolls).filter(
            JobOrderRolls.status == 'shipped',
            JobOrderRolls.created_at.between(start_date, end_date)
        ).count()
        return total_shipped_orders