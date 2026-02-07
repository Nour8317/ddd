from core.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Float, ForeignKey, func
from sqlalchemy.orm import relationship

class Form(Base):
    __tablename__ = "form"
    id = Column(Integer, primary_key=True, index=True)
    form_number = Column(String)
    form_design = Column(String, nullable=True)
    design_file = Column(String, nullable=True) 
    item_name = Column(String, nullable=True)
    dimensions = Column(String, nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    american_boxes = relationship("AmericanBox", back_populates="form")
    sheet_cartons = relationship("SheetCarton", back_populates="form")  
    rolls = relationship("Rolls", back_populates="form")  
