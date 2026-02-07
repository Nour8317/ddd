from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base

class OrderStep(Base):
    __tablename__ = "order_steps"

    id = Column(Integer, primary_key=True, index=True)
    step_name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    step_order = Column(Integer, nullable=False)
    status = Column(String, default="pending")  

    american_box_id = Column(Integer, ForeignKey("american_box.id"), nullable=True)
    sheet_carton_id = Column(Integer, ForeignKey("sheet_carton.id"), nullable=True)
    roll_id = Column(Integer, ForeignKey("rolls.id"), nullable=True)

    american_box = relationship("AmericanBox", back_populates="order_steps")
    sheet_carton = relationship("SheetCarton", back_populates="order_steps")
    roll = relationship("Rolls", back_populates="order_steps")
