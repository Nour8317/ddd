from sqlalchemy import Column, Integer, String, Double, Text, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from core.database import Base


class ComponentInvoice(Base):
    __tablename__ = "component_invoice"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(Text)
    supplier_id = Column(Integer, ForeignKey("supplier.id", ondelete="CASCADE"))
    component_purchase_order_id = Column(Integer, ForeignKey("component_purchase_order.id"))
    component_id = Column(Integer, ForeignKey("component.id"))
    amount = Column(Double, nullable=False)
    currency = Column(String(10))
    status = Column(String(50))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"))
    outstanding_balance = Column(Double)
    file = Column(String, nullable=True)
    
    supplier = relationship("Supplier", back_populates="component_invoices")
    purchase_order = relationship("ComponentPurchaseOrder", back_populates="invoices")
    component = relationship("Component", back_populates="invoices")
    currency_account = relationship("SupplierCurrencyAccount", back_populates="invoices")
    payments = relationship("ComponentPayment", back_populates="invoice")
