from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship, backref
from datetime import datetime
from core.database import Base

class RawMaterial(Base):
    __tablename__ = "raw_material"

    id = Column(Integer, primary_key=True)
    serial_number = Column(String, unique=True)
    category = Column(String, nullable=True)
    supplier_name = Column(String, nullable=True)
    degree = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    paper_type = Column(String, nullable=False)
    roll_width = Column(Float, nullable=False)
    gsm = Column(Float, nullable=False)
    received_at = Column(DateTime, default=datetime.utcnow)
    job_order_id = Column(Integer, nullable=False)
    weight = Column(Float, nullable=True)
    status = Column(String, default="Not priced")
    summary_id = Column(Integer, ForeignKey("raw_materials_summary.id", ondelete="SET NULL"), nullable=True)
    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"), nullable=True)
    supplier_id = Column(Integer, ForeignKey("supplier.id"), nullable=True)
    po_id = Column(Integer, ForeignKey("purchase_order.id"), nullable=True)
    
    supplier = relationship("Supplier", backref=backref("raw_materials", passive_deletes=True))
    currency_account = relationship("SupplierCurrencyAccount", backref=backref("raw_materials", passive_deletes=True))
    summary = relationship("RawMaterialsSummary", back_populates="raw_materials")
    paper_rolls = relationship(
        "PaperRoll",
        backref=backref("raw_material", passive_deletes=True),  
        passive_deletes=True
    )
    