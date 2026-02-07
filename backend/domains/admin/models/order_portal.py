from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, func
from core.database import Base
from sqlalchemy.orm import relationship

class OrderPortal(Base):
    __tablename__ = "order_portal"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("client_account.id"), nullable=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id"), nullable=True)
    item = Column(String(100))
    american_box_id = Column(Integer, ForeignKey("american_box.id"), nullable=True)
    sheet_carton_id = Column(Integer, ForeignKey("sheet_carton.id"), nullable=True)
    rolls_id = Column(Integer, ForeignKey("rolls.id"), nullable=True)
    quantity = Column(Integer)
    notes = Column(Text, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(TIMESTAMP, server_default=func.now())
    started_at = Column(TIMESTAMP, nullable=True)

    job_order = relationship("JobOrder", back_populates="order_portal")

    client = relationship("ClientAccount", back_populates="orders")
    american_box = relationship("AmericanBox", back_populates="orders")
    sheet_carton = relationship("SheetCarton", back_populates="orders")
    rolls = relationship("Rolls", back_populates="orders")