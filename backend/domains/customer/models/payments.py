from sqlalchemy import Column, Integer, Float, Text, ForeignKey, TIMESTAMP, func,JSON,String
from core.database import Base

class FinalPayment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("final_item_invoice.id", ondelete="CASCADE"))
    payment_amount = Column(Float, nullable=False)
    payment_method_id = Column(Integer, ForeignKey("payment_methods.id"))
    currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    additional_feilds = Column(JSON, nullable=True)
    payment_method = Column(String, nullable=True)
    payment_date = Column(TIMESTAMP(timezone=True), server_default=func.now())
    notes = Column(Text, nullable=True)
    file = Column(String, nullable=True)

    # invoice = relationship("FinalItemInvoice", back_populates="payments")
