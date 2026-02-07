from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Float, String
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrderPortal(Base):
    __tablename__ = "job_order_portal"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"))
    order_portal_id = Column(Integer, ForeignKey("order_portal.id", ondelete="CASCADE"))
    created_at = Column(DateTime, default=datetime.utcnow)
