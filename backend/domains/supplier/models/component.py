from sqlalchemy import Float, Column, Integer, String, Boolean
from core.database import Base
from sqlalchemy.orm import relationship


class Component(Base):
    __tablename__ = "component"

    id = Column(Integer, primary_key=True, index=True)
    category_type = Column(String(100))
    material_name = Column(String(100))
    material_type = Column(String(100))
    code = Column(String(100), index=True)
    length = Column(Float)
    width = Column(Float)
    thickness = Column(Float)
    color = Column(String(100))
    dimensions = Column(String(100))
    color_code = Column(String(100))
    sku_code = Column(String(100), unique=True, index=True)
    supplier_components = relationship("SupplierComponent", back_populates="component")
    purchase_orders = relationship("ComponentPurchaseOrder", back_populates="component")
    invoices = relationship("ComponentInvoice", back_populates="component")

    supplier_components = relationship("SupplierComponent", back_populates="component")