from datetime import datetime
from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy import TIMESTAMP, Column, String, Text, Integer, func, JSON

class PaymentMethods(Base):
    __tablename__ = "payment_methods"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    attributes = Column(JSON, nullable=True)
    type = Column(String(255), nullable=True)

    created_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=func.now(),
        default=datetime.utcnow
    )
    
    item_invoices = relationship("ItemInvoice", back_populates="payment_method")
    performa_invoices = relationship("PerformaInvoice", back_populates="payment_method")
