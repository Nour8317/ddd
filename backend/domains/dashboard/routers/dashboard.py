from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, date, timedelta
from typing import Optional
from domains.dashboard.services.dashboard_service import DashboardService
from core.database import get_db
from core.jwt_handler import get_current_admin

router = APIRouter()

def validate_date_range(start_date: Optional[datetime], end_date: Optional[datetime]):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date cannot be after end_date",
        )


@router.get("/admin/dashboard-summary")
def get_dashboard_summary(
    filter_type: str = Query(
        ...,
        description="Time filter: daily, monthly, quarterly, yearly, custom",
        regex="^(daily|monthly|quarterly|yearly|custom)$"
    ),
    start_date: Optional[datetime] = Query(
        None, description="Start date (required for custom filter)"
    ),
    end_date: Optional[datetime] = Query(
        None, description="End date (required for custom filter)"
    ),
    db: Session = Depends(get_db),
    dependency=Depends(get_current_admin),
):
    now = datetime.utcnow()

    if filter_type == "daily":
        start_date = datetime.combine((now - timedelta(days=1)).date(), datetime.min.time())
        end_date = datetime.combine(now.date(), datetime.max.time())

    elif filter_type == "monthly":
        first_day_of_current_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        start_date = (first_day_of_current_month - timedelta(days=1)).replace(day=1)
        end_date = now.replace(hour=23, minute=59, second=59, microsecond=999999)

    elif filter_type == "quarterly":
        quarter_start_month = ((now.month - 1) // 3) * 3 + 1
        start_date = now.replace(
            month=quarter_start_month,
            day=1,
            hour=0,
            minute=0,
            second=0,
            microsecond=0,
        ) - timedelta(days=1)
        start_date = start_date.replace(month=start_date.month - 3, day=1)
        end_date = now.replace(hour=23, minute=59, second=59, microsecond=999999)

    elif filter_type == "yearly":
        start_date = now.replace(
            year=now.year - 1, month=1, day=1, hour=0, minute=0, second=0, microsecond=0
        )
        end_date = now.replace(hour=23, minute=59, second=59, microsecond=999999)

    elif filter_type == "custom":
        if not start_date or not end_date:
            raise HTTPException(
                status_code=400,
                detail="start_date and end_date are required for custom filter",
            )
        validate_date_range(start_date, end_date)

    return DashboardService.get_dashboard_summary(db, start_date, end_date)
