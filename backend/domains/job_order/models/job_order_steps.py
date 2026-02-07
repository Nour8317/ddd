from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, CheckConstraint, func
from sqlalchemy.orm import relationship
from core.database import Base  


class JobOrderStep(Base):
    __tablename__ = "job_order_steps"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=False)

    step = Column(String, nullable=False)
    status = Column(String, nullable=True)  

    start_time = Column(DateTime, nullable=True)
    stop_time = Column(DateTime, nullable=True)
    reactivate_time = Column(DateTime, nullable=True)

    stop_reason = Column(String, nullable=True)

    production_quantity = Column(Integer, nullable=False, default=0)
    waste_quantity = Column(Integer, nullable=False, default=0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    # job_order = relationship("JobOrder", back_populates="steps")

    __table_args__ = (
        CheckConstraint("production_quantity >= 0", name="check_production_quantity_non_negative"),
        CheckConstraint("waste_quantity >= 0", name="check_waste_quantity_non_negative"),
    )
