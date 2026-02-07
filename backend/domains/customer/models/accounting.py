from sqlalchemy import Column, ForeignKey, Integer, String, JSON, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from core.database import Base


class Accounting(Base):
    __tablename__ = "accounting"

    id = Column(Integer, primary_key=True, index=True)
    client_account_id = Column(Integer,ForeignKey("client_account.id", ondelete="CASCADE"))
    contact_person = Column(String(255))
    tax_code = Column(String(255))
    billing_address = Column(String)
    shipping_address = Column(String)
    additional_attributes = Column(JSONB)  
    created_by = Column(Integer)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_by = Column(Integer)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())


    client = relationship("ClientAccount", back_populates="accountings")
    currency_accounts = relationship(
        "CurrencyAccount",
        back_populates="accounting",
        cascade="all, delete-orphan"
    )
    performa_invoices = relationship("PerformaInvoice", back_populates="accounting")