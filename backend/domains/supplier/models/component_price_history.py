from sqlalchemy import Column, Integer, Double, String, Text, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy.sql import func


class ComponentPriceHistory(Base):
    __tablename__ = "component_price_history"

    id = Column(Integer, primary_key=True, index=True)
    supplier_component_id = Column(Integer, ForeignKey("supplier_component.id", ondelete="CASCADE"))
    unit = Column(String(100))
    price = Column(Double)
    currency = Column(String(20))
    changed_by = Column(Integer, ForeignKey("employee.id"))
    changed_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    reason = Column(Text)

    supplier_component = relationship("SupplierComponent", back_populates="price_history")
    changed_by_user = relationship("Employee")
