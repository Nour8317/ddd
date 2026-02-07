from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, Float, String, Index
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrder(Base):
    __tablename__ = "job_orders"

    id = Column(Integer, primary_key=True, index=True)
    working_width = Column(Float, nullable=False)
    calculated_weight = Column(Float, nullable=True)
    order_type = Column(String, nullable=False)
    meter_length = Column(Float, nullable=True)
    expected_trim_percentage = Column(Float, nullable=True)
    expected_trim_weight = Column(Float, nullable=True)
    roll_width = Column(Float, nullable=True)
    status = Column(String, default="pending", index=True)  
    total_produced_weight = Column(Float, default=0.0)
    total_waste_weight = Column(Float, default=0.0)
    total_trim_waste = Column(Float, default=0.0)
    progress = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)  
    started_at = Column(DateTime)
    ended_at = Column(DateTime, nullable=True)

    sheet_cartons = relationship("JobOrderSheetCarton", back_populates="job_order", cascade="all, delete",foreign_keys="JobOrderSheetCarton.job_order_id")
    rolls = relationship("JobOrderRolls", back_populates="job_order", cascade="all, delete",foreign_keys="JobOrderRolls.job_order_id")
    american_boxes = relationship("JobOrderAmericanBox", back_populates="job_order", cascade="all, delete",foreign_keys="JobOrderAmericanBox.job_order_id")
    
    order_portal = relationship("OrderPortal", back_populates="job_order", uselist=False)

    # steps = relationship("JobOrderStep", back_populates="job_order", cascade="all, delete")
    roll_associations = relationship(
        "FlutRollPaperAssociations",  
        back_populates="job_order",
        cascade="all, delete-orphan"
    )
    job_order_layers = relationship(
        "JobOrderLayers",
        backref="job_order",
        cascade="all, delete-orphan"
    )
    clients = relationship("ClientAccount", secondary="client_job_orders", back_populates="job_orders")
    analytics = relationship(
        "JobOrderAnalytics",
        back_populates="job_order",
        uselist=False,
        cascade="all, delete-orphan"
    )

Index("ix_job_orders_status_created_at", JobOrder.status, JobOrder.created_at)
