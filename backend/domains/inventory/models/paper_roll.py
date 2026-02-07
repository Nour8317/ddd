from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base

class PaperRoll(Base):
    __tablename__ = "paper_rolls"

    id = Column(Integer, primary_key=True, index=True)
    raw_id = Column(Integer, ForeignKey("raw_material.id", ondelete="CASCADE"))
    summary_id = Column(Integer, ForeignKey("raw_materials_summary.id", ondelete="CASCADE"), nullable=True)
    roll_id = Column(Integer, nullable=False)
    paper_type = Column(String, nullable=False)
    gsm = Column(Float, nullable=False)
    roll_width = Column(Float, nullable=False)
    job_order_id = Column(Integer)
    serial_number = Column(String, nullable=False, unique=True)
    status = Column(String, nullable=False, default="available")
    degree = Column(String)
    category = Column(String)
    weight = Column(Float)
    cost = Column(Float)
    currency = Column(String)
    po_id = Column(Integer, ForeignKey("purchase_order.id"), nullable=True)

    job_order_links = relationship("JobOrderFlutRoll", back_populates="paper_roll")
    summary = relationship("RawMaterialsSummary", back_populates="paper_rolls")
    purchase_order = relationship("PurchaseOrder", back_populates="paper_rolls")
    roll_associations = relationship("FlutRollPaperAssociations", back_populates="paper_roll")


