from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base

class AdhesivesGlue(Base):
    __tablename__ = "adhesives_glue"

    id = Column(Integer, primary_key=True, index=True)
    material_name = Column(String, nullable=True)
    material_type = Column(String, nullable=True)
    weight = Column(Float)
    quantity = Column(Integer)
    supplier_name = Column(String)
    received_at = Column(DateTime, default=datetime.utcnow)
    po_id = Column(Integer, ForeignKey("component_purchase_order.id"), nullable=True)

    supplier_id = Column(Integer, ForeignKey("supplier.id"), nullable=True)
    supplier_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"), nullable=True)

    supplier = relationship("Supplier", back_populates="adhesives")
    supplier_currency_account = relationship("SupplierCurrencyAccount")
