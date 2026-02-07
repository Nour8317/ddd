from sqlalchemy import Column, Integer, String, ForeignKey, Float, TIMESTAMP, func
from sqlalchemy.orm import relationship
from core.database import Base


class CurrencyAccount(Base):
    __tablename__ = "currency_account"

    id = Column(Integer, primary_key=True, index=True)
    accounting_id = Column(Integer, ForeignKey("accounting.id", ondelete="CASCADE"))
    currency = Column(String(50))
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    client_id = Column(Integer, ForeignKey("client_account.id", ondelete="CASCADE"))
    outstanding_balance = Column(Float, default=0.0)
    amount_paid = Column(Float, default=0.0)

    american_boxes = relationship("AmericanBox", back_populates="currency_account")
    sheet_cartons = relationship("SheetCarton", back_populates="currency_account")
    rolls = relationship("Rolls", back_populates="currency_account")
    accounting = relationship("Accounting", back_populates="currency_accounts")
    item_invoices = relationship("ItemInvoice", back_populates="currency_account")
    performa_invoices = relationship("PerformaInvoice", back_populates="currency_account")
