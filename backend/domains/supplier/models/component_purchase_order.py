from sqlalchemy import Column, Integer, String, Double, Text, TIMESTAMP, Date, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from core.database import Base


class ComponentPurchaseOrder(Base):
    __tablename__ = "component_purchase_order"

    id = Column(Integer, primary_key=True, index=True)
    po_number = Column(Text)
    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id", ondelete="CASCADE"))
    supplier_id = Column(Integer, ForeignKey("supplier.id", ondelete="CASCADE"))
    status = Column(Text)
    total_amount = Column(Double)
    currency = Column(String(10))
    supplier_component_id = Column(Integer, ForeignKey("supplier_component.id"))
    created_by = Column(Integer, ForeignKey("employee.id"))
    component_id = Column(Integer, ForeignKey("component.id"))
    description = Column(Text)
    unit = Column(String(50))
    quantity = Column(Double)
    weight_in_tons = Column(Double)
    expected_delivery_date = Column(Date)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    po_type = Column(String)

    supplier_component = relationship("SupplierComponent", back_populates="purchase_orders")
    component = relationship("Component", back_populates="purchase_orders")
    supplier = relationship("Supplier", back_populates="purchase_orders")
    currency_account = relationship("SupplierCurrencyAccount", back_populates="purchase_orders")
    created_by_user = relationship("Employee")

    goods_received_notes = relationship("GoodsReceivedNote", back_populates="component_purchase_order")
    invoices = relationship("ComponentInvoice", back_populates="purchase_order")
