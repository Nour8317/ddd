from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base


class PackingListItem(Base):
    __tablename__ = "packing_list_item"
    id = Column(Integer, primary_key = True, index=True)
    packing_list_id = Column(Integer, ForeignKey("packing_list.id"), nullable=True)
    item_serial = Column(String)
    job_order_item_id = Column(Integer)
    item_id = Column(Integer)
    type = Column(String)
    packing_list = relationship("PackingList", back_populates="items")