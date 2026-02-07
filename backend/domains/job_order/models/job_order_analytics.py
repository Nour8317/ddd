from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base

class JobOrderAnalytics(Base):
    __tablename__ = "job_order_analytics"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), unique=True, nullable=False)
    
    total_production_weight = Column(Float, default=0.0)
    total_waste = Column(Float, default=0.0)
    trim_waste = Column(Float, default=0.0)
    actual_waste = Column(Float, default=0.0)
    actual_meter_length = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    job_order = relationship(
        "JobOrder",
        back_populates="analytics"
    )