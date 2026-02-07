from sqlalchemy import Column, Integer, String, Double, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from core.database import Base

class PerformaInvoice(Base):
    __tablename__ = "performa_invoice"

    id = Column(Integer, primary_key=True, index=True)
    invoice_code = Column(String)
    item_name = Column(String(255), nullable=False)
    item_type = Column(String(255))
    quantity = Column(Integer)
    weight = Column(Double)
    payment_type = Column(Integer, ForeignKey("payment_methods.id"))
    paymet_terms = Column(String(255))
    notes = Column(Text)
    accounting_id = Column(Integer, ForeignKey("accounting.id")) 
    unit_price = Column(Double)
    total_price = Column(Double)
    currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    status = Column(String(100))
    additional_attributes = Column(JSON)

    payment_method = relationship("PaymentMethods", back_populates="performa_invoices")
    accounting = relationship("Accounting", back_populates="performa_invoices")  
    currency_account = relationship("CurrencyAccount", back_populates="performa_invoices")
