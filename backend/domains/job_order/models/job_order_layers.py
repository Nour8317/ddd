from sqlalchemy import Column, Integer, Float, ForeignKey, TIMESTAMP, String, func
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrderLayers(Base):
    __tablename__ = "job_order_layers"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=False)
    layer_number = Column(Integer, nullable=False)
    allocated_width = Column(Float, nullable=True)
    trim_waste = Column(Float, nullable=True, default=0.0)
    calculated_weight = Column(Float, nullable=True)
    remaining_weight = Column(Float, nullable=True)
    paper_type = Column(String(100), nullable=False)
    GSM = Column(Float, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    roll_associations = relationship(
        "FlutRollPaperAssociations",
        back_populates="job_order_layers",
        primaryjoin="JobOrderLayers.id == FlutRollPaperAssociations.job_order_layer_id"
    )


