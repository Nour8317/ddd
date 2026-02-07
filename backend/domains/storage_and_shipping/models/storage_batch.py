from sqlalchemy import Column, ForeignKey, Integer, String, DateTime, Enum, Float
from sqlalchemy.orm import relationship
from core.database import Base
import enum


class StorageBatch(Base):
    __tablename__ = "storage_batch"

    id = Column(Integer, primary_key=True, index=True)
    quantity = Column(Integer)
    batch_serial = Column(String)
    
    item_type = Column(String, nullable=False)
    storage_id = Column(Integer, ForeignKey("storage.id"), nullable=False)
    carton_length = Column(Float)
    carton_width = Column(Float)
    carton_height = Column(Float)
    client_name = Column(String)
    item_name = Column(String)
    unit_price = Column(Float)
    sheet_length = Column(Float)
    pallet_index = Column(Integer)
    status = Column(String)
    created_at = Column(DateTime)

    storage = relationship("Storage", back_populates="batches")
