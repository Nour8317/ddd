from sqlalchemy import Column, Integer, String, Double, ForeignKey, Text, TIMESTAMP
from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy.sql import func


class SupplierComponent(Base):
    __tablename__ = "supplier_component"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("supplier.id", ondelete="CASCADE"))
    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id", ondelete="CASCADE"))
    component_id = Column(Integer, ForeignKey("component.id", ondelete="RESTRICT"))
    currency = Column(String(100))
    supplier_sku_code = Column(Text)
    price = Column(Double)
    unit = Column(String(100))
    last_price_updated_by = Column(Integer, ForeignKey("employee.id", ondelete="NO ACTION"))
    last_price_updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

    component = relationship("Component", back_populates="supplier_components")
    supplier = relationship("Supplier", back_populates="supplier_components")
    supp_currency_account = relationship("SupplierCurrencyAccount", back_populates="supplier_components")
    last_updated_by = relationship("Employee")

    price_history = relationship("ComponentPriceHistory", back_populates="supplier_component")
    purchase_orders = relationship("ComponentPurchaseOrder", back_populates="supplier_component")

    __table_args__ = (
        # unique constraint (supp_currency_account_id, component_id)
    )
