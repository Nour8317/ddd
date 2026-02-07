from sqlalchemy import Column, Float, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship, backref
from datetime import datetime
from core.database import Base

class RawMaterialsSummary(Base):
    __tablename__ = "raw_materials_summary"

    id = Column(Integer, primary_key=True)
    category = Column(String, nullable=False)
    supplier_name = Column(String, nullable=True)  
    degree = Column(String, nullable=False)
    paper_type = Column(String, nullable=False)
    roll_width = Column(Float, nullable=False)
    gsm = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    weight = Column(Float, nullable=True)
    supp_id = Column(Integer, ForeignKey('supplier.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    raw_materials = relationship("RawMaterial", back_populates="summary", cascade="all, delete")
    paper_rolls = relationship("PaperRoll", back_populates="summary", cascade="all, delete-orphan")
