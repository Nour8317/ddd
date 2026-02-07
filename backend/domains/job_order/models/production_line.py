from datetime import datetime
from typing import List, Optional
from sqlalchemy import Column, Float, Integer, String, DateTime, ForeignKey,Index
from sqlalchemy.dialects.postgresql import INTERVAL
from sqlalchemy.orm import relationship
from core.database import Base

class ProductionLine(Base):
    __tablename__ = 'production_line'

    id = Column(Integer, primary_key=True, index=True)
    step_id = Column(Integer, ForeignKey('order_steps.id',ondelete="CASCADE"), nullable=False)
    job_order_id = Column(Integer, ForeignKey('job_orders.id',ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(50), nullable=False, default="pending")  
    weight = Column(Float, nullable=True)
    sheet_weight = Column(Float, nullable=True)
    production_weight = Column(Float, nullable=True)
    actual_meter_length = Column(Float)
    waste = Column(Float, nullable=True)
    quantity = Column(Integer, nullable=True)
    length = Column(Float, nullable=True)
    width = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    eta = Column(INTERVAL, nullable=True)


    job_order = relationship("JobOrder", backref="production_lines", foreign_keys=[job_order_id])
    step = relationship("OrderStep", backref="production_lines", foreign_keys=[step_id])


    __table_args__ = (
        Index("ux_production_joborder_step", "job_order_id", "step_id", unique=True),
    )
