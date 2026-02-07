from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from core.database import Base
from datetime import datetime

class PackingList(Base):
    __tablename__ = "packing_list"
    id = Column(Integer, primary_key = True, index=True)
    name = Column(String)
    description = Column(Text)
    order_type = Column(String)
    car_number = Column(String)
    driver_name = Column(String)
    number_of_orders = Column(Integer)
    shipped_by = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship("PackingListItem", back_populates="packing_list")
    invoices = relationship("PackingListInvoice", back_populates="packing_list")