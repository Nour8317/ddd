from sqlalchemy import Column, Integer, Float, ForeignKey, TIMESTAMP, String, func
from sqlalchemy.orm import relationship
from core.database import Base

class FlutRollPaperAssociations(Base):
    __tablename__ = "flut_roll_paper_associations"

    id = Column(Integer, primary_key=True, index=True)
    job_order_layer_id = Column(Integer, ForeignKey("job_order_layers.id", ondelete="CASCADE"), nullable=True)
    paper_roll_id = Column(Integer, ForeignKey("paper_rolls.id", ondelete="NO ACTION"), nullable=True)
    allocated_weight = Column(Float, nullable=True)
    weight_for_return = Column(Float)
    waste_weight = Column(Float)
    serial_number = Column(String, nullable=True)
    layer_number = Column(Integer, nullable=False)
    job_order_id = Column(Integer, ForeignKey("job_orders.id"))
    user_id = Column(Integer, ForeignKey("employee.id"))
    flute_id = Column(Integer, ForeignKey("flut.id"))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    trim_cm = Column(Integer)
    trim_waste = Column(Integer)
    flute = relationship("Flut", back_populates="roll_associations")
    paper_roll = relationship("PaperRoll", back_populates="roll_associations")
    job_order_layers = relationship("JobOrderLayers", back_populates="roll_associations")
    job_order = relationship(
        "JobOrder",
        back_populates="roll_associations"
    )
    job_order_layers = relationship(
        "JobOrderLayers",
        back_populates="roll_associations"
    )

    # user = relationship("Employee", back_populates="roll_associations")