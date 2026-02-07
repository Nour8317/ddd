from sqlalchemy import Column, Integer, ForeignKey, TIMESTAMP, func, String, Float, Index
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrderRolls(Base):
    __tablename__ = "job_order_rolls"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=False)
    roll_id = Column(Integer, ForeignKey("rolls.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, nullable=True)  
    created_at = Column(TIMESTAMP, server_default=func.now(), index=True)  
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    status = Column(String, nullable=True, index=True)  
    serial_number = Column(String, nullable=True)
    produced_weight = Column(Float, default=0.0)
    total_waste = Column(Float, default=0.0)
    stored_quantity = Column(Float, default=0.0)
    unit_price = Column(Float, default=0.0)
    stored_at = Column(TIMESTAMP)
    shipped_at = Column(TIMESTAMP)

    job_order = relationship("JobOrder", back_populates="rolls", foreign_keys=[job_order_id])
    roll = relationship("Rolls", back_populates="job_orders", foreign_keys=[roll_id])
    flut_rolls = relationship("JobOrderFlutRoll", back_populates="roll", cascade="all, delete")   
    invoices = relationship("ItemInvoice", back_populates="job_order_rolls")
    qc = relationship("QC", back_populates="job_order_rolls", uselist=False)

    storage = relationship(
        "Storage",
        back_populates="job_order_rolls",
        uselist=False
    )


Index("ix_job_order_rolls_status_created_at", JobOrderRolls.status, JobOrderRolls.created_at)

