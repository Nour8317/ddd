from sqlalchemy import Column, Float, Integer, String, ForeignKey
from core.database import Base

class TapeSummary(Base):
    __tablename__ = "tape_summary"

    id = Column(Integer, primary_key=True, index=True)
    item = Column(String, nullable=True)
    width = Column(Float, nullable=True)
    thickness = Column(String, nullable=True)
    total_quantity = Column(Integer, nullable=True)
    total_gross_weight = Column(Float, nullable=True)
