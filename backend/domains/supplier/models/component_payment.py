from sqlalchemy import Column, Integer, Double, TIMESTAMP, ForeignKey,String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from core.database import Base


class ComponentPayment(Base):
    __tablename__ = "component_payment"

    id = Column(Integer, primary_key=True, index=True)
    component_invoice_id = Column(Integer, ForeignKey("component_invoice.id"))
    supplier_id = Column(Integer, ForeignKey("supplier.id", ondelete="CASCADE"))
    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"))
    amount = Column(Double, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    currency = Column(String(10), nullable=True)
    file = Column(String, nullable=True)

    invoice = relationship("ComponentInvoice", back_populates="payments")
    supplier = relationship("Supplier", back_populates="component_payments")
    currency_account = relationship("SupplierCurrencyAccount", back_populates="component_payments")
