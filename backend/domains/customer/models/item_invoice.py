from sqlalchemy import Column, Integer, String, Text, ForeignKey, Double, TIMESTAMP, func
from sqlalchemy.orm import relationship
from core.database import Base


class ItemInvoice(Base):
    __tablename__ = "item_invoice"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String(100), nullable=False)

    job_order_american_box_id = Column(Integer, ForeignKey("job_order_american_box.id", ondelete="SET NULL"))
    job_order_sheet_carton_id = Column(Integer, ForeignKey("job_order_sheet_carton.id", ondelete="SET NULL"))
    job_order_rolls_id = Column(Integer, ForeignKey("job_order_rolls.id", ondelete="SET NULL"))
    currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    payment_type = Column(Integer, ForeignKey("payment_methods.id"))
    payment_terms = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    notes = Column(Text)
    total_price = Column(Double)
    

    job_order_american_box = relationship("JobOrderAmericanBox", back_populates="invoices", lazy="joined")
    job_order_sheet_carton = relationship("JobOrderSheetCarton", back_populates="invoices", lazy="joined")
    job_order_rolls = relationship("JobOrderRolls", back_populates="invoices", lazy="joined")
    payment_method = relationship("PaymentMethods", back_populates="item_invoices", lazy="joined")
    currency_account = relationship("CurrencyAccount", back_populates="item_invoices", lazy="joined")
