from datetime import datetime
from sqlalchemy.orm import Session
from domains.dashboard.repositories.dashboard import DashboardRepository

class DashboardService:
    @staticmethod
    def get_dashboard_summary(db: Session, start_date: datetime, end_date: datetime):
        total_production_weight = DashboardRepository.get_total_production_weight(db, start_date, end_date)
        total_waste = DashboardRepository.get_total_waste(db, start_date, end_date)
        total_trim_waste = DashboardRepository.get_total_trim_waste(db, start_date, end_date)
        uncompleted_orders = DashboardRepository.get_uncompleted_orders(db, start_date, end_date)
        total_stored_orders = DashboardRepository.get_total_stored_orders(db, start_date, end_date)
        total_shipped_orders = DashboardRepository.get_total_shipped_orders(db, start_date, end_date)
        total_american_boxes = DashboardRepository.get_total_american_box_orders(db, start_date, end_date)
        total_sheet_cartons = DashboardRepository.get_total_sheet_carton_orders(db, start_date, end_date)
        total_rolls = DashboardRepository.get_total_rolls_orders(db, start_date, end_date)
        total_job_orders = DashboardRepository.get_total_job_orders(db, start_date, end_date)
        total_pending_orders = DashboardRepository.pending_job_orders(db, start_date, end_date)
        total_inprogress_orders = DashboardRepository.get_inprogress_job_orders(db, start_date, end_date)
        total_completed_orders = DashboardRepository.get_completed_job_orders(db, start_date, end_date)

        return {
            "total_american_boxes": total_american_boxes,
            "total_sheet_cartons": total_sheet_cartons,
            "total_rolls": total_rolls,
            "total_job_orders": total_job_orders,
            "total_pending_orders": total_pending_orders,
            "total_inprogress_orders": total_inprogress_orders,
            "total_completed_orders": total_completed_orders,
            "total_production_weight": total_production_weight,
            "total_waste": total_waste,
            "total_trim_waste": total_trim_waste,
            "uncompleted_orders": uncompleted_orders,
            "total_stored_orders": total_stored_orders,
            "total_shipped_orders": total_shipped_orders
        }