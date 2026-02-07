from sqlalchemy import Column, BigInteger, Text, ForeignKey, Numeric, Date, String, TIMESTAMP, Integer, Float
from sqlalchemy.sql import func
from core.database import Base
from sqlalchemy.orm import relationship

class Invoice(Base):
    __tablename__ = "invoice"

    id = Column(BigInteger, primary_key=True, index=True)
    invoice_number = Column(Text)
    supplier_id = Column(BigInteger, ForeignKey("supplier.id"))
    purchase_order_id = Column(BigInteger, ForeignKey("purchase_order.id"))
    amount = Column(Numeric(18, 6), nullable=False)
    currency = Column(String(10))
    status = Column(String(50))
    invoice_date = Column(Date)
    created_at = Column(TIMESTAMP, server_default=func.now())

    supp_currency_account_id = Column(Integer, ForeignKey("supplier_currency_account.id"))
    outstanding_balance = Column(Numeric(18, 6), nullable=False)
    supplier = relationship("Supplier", back_populates="invoices")
    payments = relationship("Payment", back_populates="invoice")
    purchase_order = relationship("PurchaseOrder", backref="invoices")
    files = relationship("InvoiceFile", back_populates="invoice", cascade="all, delete-orphan")