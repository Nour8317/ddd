from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from core.database import Base
from datetime import datetime

class PackingListInvoice(Base):
    __tablename__ = "packing_list_invoice"

    id = Column(Integer, primary_key=True, index=True)
    packing_list_id = Column(Integer, ForeignKey("packing_list.id"), nullable=False)
    batch_serial = Column(String, nullable=False)
    job_order_item_id = Column(Integer, nullable=True)
    item_name = Column(String(255))
    type = Column(String(50))
    unit_cost = Column(Float)
    quantity = Column(Float)
    total = Column(Float)
    currency = Column(String(10))
    client_name = Column(String(255), nullable=True)
    client_email = Column(String(255), nullable=True)
    client_phone = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    packing_list = relationship("PackingList", back_populates="invoices")
