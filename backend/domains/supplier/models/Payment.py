from sqlalchemy import Column, BigInteger, Text, ForeignKey, Numeric, Date, String, TIMESTAMP,JSON
from sqlalchemy.sql import func
from core.database import Base
from sqlalchemy.orm import relationship

class Payment(Base):
    __tablename__ = "payment"

    id = Column(BigInteger, primary_key=True, index=True)
    invoice_id = Column(BigInteger, ForeignKey("invoice.id"))
    supplier_currency_account_id = Column(BigInteger, ForeignKey("supplier_currency_account.id"))
    amount = Column(Numeric(18, 6), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
    file = Column(String, nullable=True)
    payment_method_id = Column(BigInteger, ForeignKey("payment_methods.id"), nullable=True)
    payment_method = Column(String, nullable=True)
    additional_fields = Column(JSON, nullable=True)
    invoice = relationship("Invoice", back_populates="payments")