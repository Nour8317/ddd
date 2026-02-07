from sqlalchemy import Column, Integer, Float, ForeignKey, TIMESTAMP, String, func
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrderFlutRoll(Base):
    __tablename__ = "job_order_flut_rolls"

    id = Column(Integer, primary_key=True, index=True)
    american_box_id = Column(Integer, ForeignKey("job_order_american_box.id", ondelete="CASCADE"), nullable=True)
    sheet_carton_id = Column(Integer, ForeignKey("job_order_sheet_carton.id", ondelete="CASCADE"), nullable=True)
    roll_id = Column(Integer, ForeignKey("job_order_rolls.id", ondelete="CASCADE"), nullable=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=True)
    flut_id = Column(Integer, ForeignKey("flut.id", ondelete="CASCADE"), nullable=True)
    paper_roll_id = Column(Integer, ForeignKey("paper_rolls.id", ondelete="CASCADE"), nullable=True)
    layer_number = Column(Integer, nullable=False)


    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    american_box = relationship("JobOrderAmericanBox", back_populates="flut_rolls")
    sheet_carton = relationship("JobOrderSheetCarton", back_populates="flut_rolls")
    roll = relationship("JobOrderRolls", back_populates="flut_rolls")
    flut = relationship("Flut")
    paper_roll = relationship("PaperRoll", back_populates="job_order_links")



