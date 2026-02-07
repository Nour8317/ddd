from sqlalchemy import Column, BigInteger, Float, Text, TIMESTAMP, ForeignKey, func, CHAR
from sqlalchemy.dialects.postgresql import BIGINT
from core.database import Base
from sqlalchemy.orm import relationship
class SupplierCurrencyAccount(Base):
    __tablename__ = "supplier_currency_account"

    id = Column(BIGINT, primary_key=True, autoincrement=True)
    supplier_id = Column(BIGINT, ForeignKey("supplier.id", ondelete="CASCADE"), nullable=False)
    currency = Column(CHAR(50), nullable=False)
    account_ref = Column(Text)
    total_outstanding_balance = Column(Float,default=0.0, nullable=False)
    total_invoice_amount = Column(Float,default=0.0, nullable=False)
    total_amount_paid = Column(Float,default=0.0, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    
    supplier = relationship("Supplier", back_populates="supplier_currency_accounts")
    supplier_components = relationship("SupplierComponent", back_populates="supp_currency_account")
    purchase_orders = relationship("ComponentPurchaseOrder", back_populates="currency_account")
    invoices = relationship("ComponentInvoice", back_populates="currency_account")
    component_payments = relationship("ComponentPayment", back_populates="currency_account")
    tapes = relationship("Tape", back_populates="supplier_currency_account")
