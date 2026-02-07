from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base


class Packaging(Base):
    __tablename__ = "packaging"

    id = Column(Integer, primary_key=True, index=True)
    material_name = Column(String, nullable=True)
    material_type = Column(String, nullable=True)
    weight = Column(Float)
    dimensions = Column(String)
    quantity = Column(Integer)
    supplier_name = Column(String)
    po_id = Column(Integer, ForeignKey("component_purchase_order.id"), nullable=True)
    received_at = Column(DateTime, default=datetime.utcnow)

    supplier_id = Column(Integer, ForeignKey("supplier.id"), nullable=True)
    supplier_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"), nullable=True)

    supplier = relationship("Supplier", back_populates="packaging_items")
    supplier_currency_account = relationship("SupplierCurrencyAccount")
