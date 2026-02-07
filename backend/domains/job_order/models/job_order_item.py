# from sqlalchemy import Column, Integer, String, ForeignKey, Float, TIMESTAMP, func
# from sqlalchemy.orm import relationship
# from app.database import Base

# class JobOrderItem(Base):
#     __tablename__ = "job_order_items"

#     id = Column(Integer, primary_key=True, index=True)
#     job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=False)
#     item_type = Column(String(50), nullable=False)  
#     item_id = Column(Integer, nullable=False)  
#     sheet_length = Column(Float)
#     sheet_width = Column(Float)
#     quantity = Column(Integer, nullable=False, default=1)
#     number_of_outs = Column(Integer)
#     created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
#     updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

#     # job_order = relationship("JobOrder", back_populates="items")
#     # flut_rolls = relationship("JobOrderFlutRoll", back_populates="job_order_item", cascade="all, delete-orphan")
